"""Run with python -IB tests/phase0.py. No SQL Server, permissions or raw data required."""
from collections import Counter
import hashlib
import io
import json
from pathlib import Path
import struct
import sys
import tempfile
import unittest
from unittest.mock import patch
import zipfile

ROOT = Path(__file__).resolve().parents[1]
A = ROOT / 'docs' / 'native-intelligence' / 'phase0'
sys.path.insert(0, str(ROOT / 'tools' / 'phase0'))
import cpp_index
import inventory
import matrix
import resources
from source_map import read
import sql_audit as audit
from sql_extract import FULL, REDACT, RETAIN, REVIEWED, mask_schemas, safe_expression, selection
from sql_tokens import inspect_module, parameter_default


class Discovery(unittest.TestCase):
    def test_digests_and_limits(self):
        data = b'TAPE' + bytes(range(128))
        fn = lambda: io.BytesIO(data)
        self.assertRaises(ValueError, inventory.read_digest, fn(), len(data) - 1)
        with tempfile.TemporaryDirectory() as d:
            folder = Path(d)
            row = inventory.record(fn, 'original.BAK', len(data), 'backup', folder)
            self.assertEqual(row['sha256'], hashlib.sha256(data).hexdigest())
            path = folder / row['media']
            self.assertEqual(path.read_bytes(), data)
            path.chmod(0o600)
            path.write_bytes(b'x' * len(data))
            self.assertRaises(ValueError, inventory.record, fn, 'original.BAK', len(data), 'backup', folder)
            self.assertEqual(path.read_bytes(), b'x' * len(data))

    def test_archive_members_fail_closed(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / 'set.zip'
            with zipfile.ZipFile(path, 'w') as z:
                for name in ('../bad.bak', 'D:/bad.bak', '/bad.bak', 'a\\b.BAK', 'A/B.bak', 'inner.zip',
                             'Media.PK2', 'too-large.dat'):
                    z.writestr(name, b'x' * (8 if name.endswith('.dat') else 1))
            rows, errors = inventory.zip_entries(path, 'set.zip', None, budget=3)
            self.assertEqual([r['path'] for r in rows], ['set.zip!/a/b.BAK', 'set.zip!/Media.PK2'])
            self.assertEqual([e['index'] for e in errors], [0, 1, 2, 4, 5, 7])
            self.assertEqual(list(path.parent.iterdir()), [path])

    def test_loose_resources_and_duplicates(self):
        self.assertEqual(inventory.kind('repo/media/server_dep/silkroad/textdata/x.txt'), 'loose resource candidate')
        self.assertEqual(inventory.kind('repo/Devel.TrN'), 'backup')
        self.assertEqual(inventory.kind('repo/Media.Pk2'), 'PK2')
        self.assertRaises(ValueError, inventory.discover, [('x', A), ('x', A)])

    def test_no_output_under_input_or_private_tree(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d) / 'source'
            root.mkdir()
            for args in ((root / 'report',), (root.parent / 'report', '--stage', root),
                         (root.parent / 'report', '--stage', root.parent / 'report/media')):
                with patch.object(sys, 'argv', ['test', str(root), *map(str, args)]), \
                     patch.object(sys, 'stderr', io.StringIO()), self.assertRaises(SystemExit) as e:
                    inventory.main()
                self.assertEqual(e.exception.code, 2)
                self.assertEqual(list(root.parent.iterdir()), [root])

    def test_bounded_winres(self):
        header = struct.pack('<IIHHHHIHHII', 3, 32, 65535, 3, 65535, 12, 0, 0, 0x409, 0, 0)
        row, = resources.winres(header + b'abc\0')
        self.assertEqual((row['resource_id'], row['offset'], row['payload_bytes']), (12, 32, 3))
        self.assertEqual(row['sha256'], hashlib.sha256(b'abc').hexdigest())
        for raw in (header[:7], header[:25], header + b'ab', b'\0' * 32):
            with self.assertRaises(ValueError):
                list(resources.winres(raw))


class LabGuards(unittest.TestCase):
    def setUp(self):
        self.header = dict(DatabaseName='Example', Position=3, BackupType=1,
                           SoftwareVersionMajor=16, CompatibilityLevel=100)
        self.name = audit.target('b' * 64, self.header)
        self.files = [dict(Type=t, FileId=i, LogicalName=t, IsPresent=True, tde=False, Size=1024)
                      for i, t in enumerate(('D', 'L'), 1)]
        self.plan = dict(files=self.files, target=self.name, header=self.header, label={'FamilyCount': 1})

    def test_reject_unreviewed_restore_types(self):
        for key, value in (('BackupType', 2), ('SoftwareVersionMajor', 17), ('CompatibilityLevel', 90),
                           ('HasIncompleteMetaData', True), ('IsDamaged', 1), ('IsSnapshot', True),
                           ('EncryptorType', 'certificate')):
            plan = dict(self.plan, header=dict(self.header, **{key: value}))
            self.assertRaises(ValueError, audit.review_set, plan)
        self.assertRaises(ValueError, audit.review_set, dict(self.plan, label={'FamilyCount': 2}))
        self.assertRaises(ValueError, audit.target, 'b' * 64, dict(self.header, DatabaseName='../invalid'))
        self.assertRaises(ValueError, audit.target, 'b' * 64, dict(self.header, Position=0))

    def test_moves_never_overwrite(self):
        with tempfile.TemporaryDirectory() as d, patch.object(audit, 'DATA', Path(d)):
            moves, params = audit.review_set(self.plan)
            self.assertEqual(moves, 'MOVE %s TO %s, MOVE %s TO %s')
            self.assertEqual(params[1], str(Path(d) / (self.name + '_1.mdf')))
            Path(params[3]).touch()
            self.assertRaises(ValueError, audit.review_set, self.plan)
            Path(params[3]).unlink()
            for key, value in (('FileId', 1), ('tde', True), ('Type', 'S'), ('IsPresent', False),
                               ('LogicalName', 'dir/file')):
                files = [self.files[0], dict(self.files[1], **{key: value})]
                self.assertRaises(ValueError, audit.plan_moves, self.name, files)

    def test_interactive_login_rejects_nonterminal(self):
        with patch.object(audit.os, 'isatty', return_value=False), self.assertRaisesRegex(ValueError, 'terminal'):
            audit.local_client('unused')

    def test_diagnostic_rows_are_failure_not_success(self):
        result = dict(target=self.name)
        row = dict(Error=2508, MessageText='The In-row data RSVD page count for object "_Test" private')
        with patch.object(audit, 'fetch', return_value=[row]), patch('builtins.print'):
            audit.check_integrity(None, result)
        self.assertEqual(result['checkdb'], 'FAIL')
        self.assertEqual(result['diagnostics'][0]['table'], '_Test')
        self.assertNotIn('private', str(result))

    def test_allowlist_not_name_prefix(self):
        table = lambda name: dict(name=name, schema='dbo')
        for name, expected in [('_RefObjItem', FULL), ('_RefLatestItemSerial', RETAIN),
                               ('_Char', REDACT), ('_RefUnexpected', REDACT), ('_User', REDACT)]:
            self.assertEqual(selection('SRO_VT_SHARD', table(name))[0], expected)
        self.assertEqual(selection('SRO_VT_ACCOUNT', table('_RefObjItem'))[0], REDACT)
        self.assertEqual(safe_expression("('unreviewed')"), 'PRIVATE_EXPRESSION')
        self.assertEqual(safe_expression('((0))'), '((0))')


class LexicalEvidence(unittest.TestCase):
    def test_dynamic_and_static_leads_are_distinct(self):
        names = {'_char': '_Char', '_other': '_Other'}
        text = "-- FROM _Other\nSELECT 'FROM _Other' FROM [dbo].[_Char]\nUPDATE _Char SET x=1"
        _, leads = inspect_module(text, names)
        self.assertEqual([(r['line'], r['operation']) for r in leads], [(2, 'READ'), (3, 'UPDATE')])
        flags, leads = inspect_module("EXEC(N'SELECT * FROM _Other')", names)
        self.assertIn('dynamic', flags)
        self.assertEqual(leads[0]['evidence'], 'DYNAMIC_LITERAL_LEAD')
        self.assertNotIn('SELECT', str(leads))
        self.assertEqual(parameter_default("@p varchar(10) = 'private' AS BEGIN", '@p'), 'PRESENT_PRIVATE')

    def test_comments_and_adjacent_cpp_strings(self):
        src = cpp_index.Source('x.cpp', 'void Test() {\n// "not"\n"a"\n "b";\n}')
        literal, = src.strings
        self.assertEqual(literal[2], 'ab')
        self.assertEqual(src.location(literal[0])['line'], 3)
        self.assertEqual(src.location(literal[0])['preceding_symbol'], 'Test')


class PublishedEvidence(unittest.TestCase):
    def test_restore_status_preserved(self):
        data = json.loads((A / 'database/backup-sets.json').read_text())
        self.assertTrue(data['inputs_rehashed'])
        self.assertEqual({s['header']['DatabaseName']: s['sha256'] for s in data['sets']}, REVIEWED)
        errors = 0
        for s in data['sets']:
            self.assertEqual((s['verification'], s['restore'], s['checkdb']), ('PASS', 'PASS', 'FAIL'))
            errors += sum(x['Error'] == 2508 for x in s['diagnostics'])
        self.assertEqual(errors, 9)

    def test_every_table_profiled_and_reconciled(self):
        cat = A / 'database/catalog'
        counts = Counter((c['database'], c['object_id']) for c in read(cat / 'columns.csv')
                         if c['kind'] == 'U' and c['null_count'] != '')
        private = json.loads((A / 'database/readback.json').read_text())['verified']
        tables = read(cat / 'tables.csv')
        self.assertEqual(len(tables), 264)
        self.assertEqual(counts, {(t['database'], t['object_id']): int(t['column_count']) for t in tables})
        for db, result in private.items():
            rows = [t for t in tables if t['database'] == db]
            self.assertEqual(len(rows), result['profiled'])
            self.assertEqual(sum(int(t['rows_exact']) for t in rows if t['extraction'] == FULL),
                             result.get('reference_rows', 0))
            self.assertEqual(sum(m['database'] == db and len(m['sha256_utf16le']) == 64
                                 for m in read(cat / 'modules.csv')), result['module_files'])
            self.assertTrue(all(t['extraction'] == selection(db, t)[0] for t in rows))
        self.assertEqual(len(read(A / 'source/db/object-review.csv')), len(read(cat / 'objects.csv')))

    def test_schema_display_names_and_cross_database_references(self):
        data = {'schemas': [dict(database='D', schema_id=1, name='dbo'),
                            dict(database='D', schema_id=7, name='UserSchema')],
                'objects': [dict(database='D', schema='UserSchema', kind='P', object_id=4, name='UserSchema_Run'),
                            dict(database='D', schema='dbo')],
                'parameters': [dict(database='D', object_id=4, object='UserSchema_Run'),
                               dict(database='B', object_id=4, object='Other')],
                'dependencies': [dict(database='B', referenced_database_name='D',
                                      referenced_schema_name='USERSCHEMA'),
                                 dict(database='B', referenced_schema_name='UnknownSchema'),
                                 dict(database='D', referencing_id=4, caller='UserSchema_Run')]}
        mask_schemas(data)
        self.assertEqual(data['objects'][0]['name'], 'private_procedure_4')
        self.assertEqual(data['parameters'][0]['object'], 'private_procedure_4')
        self.assertEqual(data['dependencies'][2]['caller'], 'private_procedure_4')
        self.assertEqual(data['parameters'][1]['object'], 'Other')
        self.assertEqual(data['schemas'][1]['name'], 'private_schema_7')
        self.assertEqual(data['objects'][0]['schema'], data['dependencies'][0]['referenced_schema_name'])
        self.assertEqual(data['objects'][1]['schema'], 'dbo')
        self.assertEqual(data['dependencies'][1]['referenced_schema_name'], 'private_schema_unresolved')
        cat = A / 'database/catalog'
        for row in read(cat / 'schemas.csv'):
            if 4 < int(row['schema_id']) < 16384:
                self.assertEqual(row['name'], 'private_schema_' + row['schema_id'])
        for row in read(cat / 'principals.csv'):
            if int(row['principal_id']) > 4 and row['is_fixed_role'] == 'False':
                self.assertEqual(row['principal'], '[redacted]')

    def test_reviewed_graph_matches_the_baseline_digests(self):
        meta = json.loads((A / 'source/comparison.json').read_text())
        for file, info in meta['source_digest'].items():
            path = A / 'source/db' / file
            # Compare the archived LF form even on Windows with autocrlf.
            self.assertEqual(hashlib.sha256(path.read_bytes().replace(b'\r\n', b'\n')).hexdigest(),
                             info['baseline_sha256'])
            self.assertEqual(len(read(path)), info['rows_before'])

    def test_native_item_inputs(self):
        rows = read(A / 'database/checks/item-fixtures.csv')
        self.assertEqual([int(r['ID']) for r in rows], [4, 11, 61, 62])
        self.assertEqual([int(r['MaxStack']) for r in rows], [50, 50, 50, 250])
        self.assertTrue(all(r['enabled_code_count'] == '1' and r['Service'] == '1' for r in rows))
        self.assertEqual(len({r['name_match'] for r in read(A / 'source/db/record-slots.csv')
                              if r['scope'] == 'ref' and '2' in r['modes']}), 123)

    def test_no_false_pk2_coverage(self):
        data = json.loads((A / 'resources/archives.json').read_text())
        self.assertEqual(data['extraction'], 'BLOCKED_NO_ARCHIVE_INPUT')
        self.assertFalse(data['internal_files'] or data['changes'] or data['discovered'])
        self.assertTrue(all(r['verified_in_archive'] == 'NOT_TESTED' for r in read(A / 'resources/media-tables.csv')))


class DeliveryChecks(unittest.TestCase):
    def setUp(self):
        self.rows = matrix.read(matrix.INPUTS / 'impact.csv')
        self.actions = matrix.read(matrix.INPUTS / 'actions.csv')

    def test_links_dependencies_and_generated_view(self):
        matrix.validate(self.rows, self.actions)
        self.assertEqual(matrix.OUTPUT.read_text(encoding='utf-8'), matrix.render(self.rows))
        self.assertEqual(len({x['Domain'] for x in self.rows}), 53)

    def test_no_unearned_pass(self):
        record = next(r for r in self.rows if r['FeatureID'] == 'CHAR-005')
        record.update(Status='PASS', SourceStatus='EXISTS_AND_VERIFIED')
        with self.assertRaisesRegex(ValueError, 'incomplete evidence'):
            matrix.validate(self.rows, self.actions)

    def test_dependency_cycle(self):
        self.rows[0]['Dependencies'] = self.rows[0]['FeatureID']
        with self.assertRaisesRegex(ValueError, 'circular prerequisite'):
            matrix.validate(self.rows, self.actions)

    def test_action_cannot_upgrade_the_classification(self):
        self.actions[0]['ExecutionClass'] = 'LIVE_SAFE'
        with self.assertRaisesRegex(ValueError, 'execution class'):
            matrix.validate(self.rows, self.actions)

    def test_wrong_action_evidence(self):
        self.actions[0]['SourceLine'] = self.actions[1]['SourceLine']
        with self.assertRaisesRegex(ValueError, 'referenced requirement'):
            matrix.validate(self.rows, self.actions)

    def test_legacy_mapping(self):
        first = next(a for a in self.actions if a['LegacyActionID'] == '1')
        first['LegacyActionID'] = '2'
        with self.assertRaisesRegex(ValueError, 'missing or duplicate legacy'):
            matrix.validate(self.rows, self.actions)


if __name__ == '__main__':
    unittest.main(verbosity=2)
