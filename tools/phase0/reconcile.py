"""Recheck approved private extracts and compare the 11 repository fixes without SQL access.

python tools/phase0/reconcile.py CHECKOUT PHASE0 PRIVATE_RUN/private NEW_DIRECTORY
Only table/profile totals, object names and classifications may leave this process.
"""
import argparse
from collections import Counter
import gzip
import hashlib
import json
from pathlib import Path
import re

from source_map import read
from sql_audit import json_file, require
from sql_extract import FULL, REVIEWED, csv_file, selection
from sql_tokens import stripped


def private_file(root, row, suffix):
    db, oid = row['database'], row['object_id']
    require(db in REVIEWED and oid.isdecimal(), 'unrecognized database or ID')
    path = root / db / (oid + suffix)
    require(not path.is_symlink() and not path.parent.is_symlink() and path.is_file(), 'missing private file')
    return path


def definition(root, row):
    # The extractor preserves the UTF-16LE module bytes between a scripting header and GO.
    data = private_file(root, row, '.sql').read_bytes()
    end = '\r\nGO\r\n'.encode('utf-16le')
    n = int(row['bytes_utf16'])
    require(data.startswith(b'\xff\xfe') and data.endswith(end) and len(data) > len(end) + n,
            'invalid private script wrapper')
    body = data[-len(end)-n:-len(end)]
    require(hashlib.sha256(body).hexdigest() == row['sha256_utf16le'], 'module hash failed')
    return body.decode('utf-16le')


def reference(root, row):
    digest = hashlib.sha256()
    n = 0
    with gzip.open(private_file(root, row, '.jsonl.gz'), 'rb') as f:
        for line in f:
            record = json.loads(line)
            require(isinstance(record, list) and len(record) == int(row['column_count']),
                    'reference shape changed')
            digest.update(line)
            n += 1
    require(n == int(row['rows_exact']) and digest.hexdigest() == row['sha256_uncompressed'],
            'reference export mismatch')
    return n


# Narrow comparisons with named source changes. Not idempotency or semantic equivalence tests.
FIXES = {
    'SQL-005': ('assign_CharID', r'\bSELECT\s+@CharID\s*=\s*CharID\b'),
    'SQL-007': ('nocount', r'\bSET\s+NOCOUNT\s+ON\b'),
    'SQL-008': ('int_counter', r'@CurCount\s+int\b'),
}


def compare(root, catalog, private, manifest):
    objects = read(catalog / 'objects.csv')
    tables = read(catalog / 'tables.csv')
    modules = read(catalog / 'modules.csv')
    files = {x['path']: x for x in manifest['files'] if x['path'].startswith('repo/sql/')
             and x['path'].lower().endswith('.sql')}
    scripts = sorted((root / 'sql').glob('SQL-*.sql'))
    require(len(files) == len(scripts) == 11, 'review new or missing SQL files')
    for path in scripts:
        sid, owner, name = path.stem.split('_', 2)
        name = name if sid == 'SQL-003' else '_' + name
        target = 'SRO_VT_' + owner.upper()
        data = path.read_bytes()
        digest = hashlib.sha256(data).hexdigest()
        require(digest == files['repo/sql/' + path.name]['sha256'], 'repeat inventory: changed SQL')
        hits = [x for x in objects if x['name'].casefold() == name.casefold() and x['kind'] in ('P', 'U', 'V')]
        local = [x for x in hits if x['database'] == target and x['schema'] == 'dbo']
        check = 'TARGET_MISSING' if not local else 'PRESENT_NEEDS_REVIEW'
        if sid == 'SQL-002' and local:
            table, = [t for t in tables if t['name'] == name and t['database'] == target]
            check = 'TARGET_EMPTY' if int(table['rows_exact']) == 0 else 'REVIEW_EXISTING_DATA'
        if sid in FIXES and local:
            m, = [m for m in modules if m['name'].casefold() == name.casefold() and m['database'] == target]
            label, pattern = FIXES[sid]
            def seen(sql):
                return int(bool(re.search(pattern, stripped(sql).replace('[', '').replace(']', ''), re.I)))
            check = '%s:restore=%d;file=%d' % (label, seen(definition(private, m)), seen(data.decode('utf-8-sig')))
        yield dict(script=path.name, sha256=digest, target=target, object=name,
                   observed='|'.join('.'.join((x['database'], x['schema'], x['kind'])) for x in hits) or 'NONE',
                   scope=check, execution='NOT_RUN')


def run(root, phase, private, out):
    catalog = phase / 'database' / 'catalog'
    require(not private.is_symlink() and not private.resolve().is_relative_to(root.resolve()),
            'extracts must stay outside checkout')
    manifest = json.loads((phase / 'inputs.json').read_text(encoding='utf-8'))
    require({x['sha256'] for x in manifest['files'] if x['category'] == 'backup'} == set(REVIEWED.values()),
            'unreviewed inputs')
    counts = {db: Counter() for db in REVIEWED}
    for row in read(catalog / 'modules.csv'):
        definition(private, row)
        counts[row['database']]['module_files'] += 1
    for row in read(catalog / 'tables.csv'):
        db = row['database']
        expected = selection(db, row)[0]
        require(row['extraction'] == expected, 'export policy changed')
        counts[db]['profiled'] += 1
        if expected == FULL:
            counts[db]['reference_files'] += 1
            counts[db]['reference_rows'] += reference(private, row)
    for db, count in counts.items():
        folder = private / db
        require(len(list(folder.glob('*.sql'))) == count['module_files'] and
                len(list(folder.glob('*.jsonl.gz'))) == count['reference_files'], 'extra private file')
    comparisons = list(compare(root, catalog, private, manifest))
    out.mkdir(parents=True, exist_ok=False)
    csv_file(out / 'script-review.csv', comparisons)
    json_file(out / 'readback.json', dict(checkout=manifest['checkout'], verified=counts))
    print('Verified private definitions and reference files; compared', len(comparisons), 'scripts without execution.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ('checkout', 'phase0', 'private', 'output'):
        parser.add_argument(arg, type=Path)
    args = parser.parse_args()
    run(args.checkout, args.phase0, args.private, args.output)
