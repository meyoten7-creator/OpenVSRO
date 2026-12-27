"""Read-only metadata, exact row/NULL/key profiles and restricted extraction.

Only for the reviewed three sets in the isolated lab created by sql_audit.py.
The complete output is PRIVATE. Only manually reviewed catalog/ files belong
in docs. No module, trigger, application SQL or data-changing test is run.
"""
import argparse
from collections import Counter, defaultdict
import csv
import gzip
import hashlib
import json
import os
from pathlib import Path
import re

import catalog
from sql_audit import check_lab, fetch, json_file, local_client, now, quoted, require, target
from sql_tokens import inspect_module, parameter_default

VERSION = 'phase0-extract/1'
REVIEWED = {
    'SRO_VT_ACCOUNT': '01edd63cb372f17516775c4ba616508b105ffc385c96872b6fc7b1d2bda561ce',
    'SRO_VT_LOG': '3f991e86b1dc8acfc2b6633205bea250ed7ea77c2a6bd1568d5d0265873c2b87',
    'SRO_VT_SHARD': 'b4d85a043ebce36c8704768dce0dfa63ff9418c8489241d8441b7902e28fa37a',
}
ALLOW = set(Path(__file__).with_name('reference.allow').read_text(encoding='utf-8').splitlines())
FULL = 'FULL_REFERENCE_DATA_EXPORTED'
RETAIN = 'RETAINED_IN_RESTORED_AUDIT_DB_AND_PROFILED'
REDACT = 'REDACTED_FOR_SENSITIVE_DATA'


def validate_restores(connect, report):
    require(report.get('inputs_rehashed') and len(report['sets']) == len(REVIEWED), 'incomplete audit manifest')
    dbs = {}
    for s in report['sets']:
        name = s['header']['DatabaseName']
        require(REVIEWED.get(name) == s['sha256'] and s['target'] == target(s['sha256'], s['header'])
                and s['verification'] == s['restore'] == 'PASS' and s['checkdb'] in ('FAIL', 'PASS'),
                'restore not reviewed for profiling')
        dbs[name] = s['target']
    require(dbs.keys() == REVIEWED.keys(), 'restore set mismatch')
    with connect() as c:
        check_lab(c, dbs.values())
        # Bind each audit DB to the backup set actually restored by this instance.
        for s in report['sets']:
            row, = fetch(c, '''SELECT TOP(1) CONVERT(varchar(36),b.backup_set_uuid) AS guid,
                  d.is_trustworthy_on, d.state_desc, d.compatibility_level, d.collation_name
                FROM msdb.dbo.restorehistory h JOIN msdb.dbo.backupset b ON b.backup_set_id=h.backup_set_id
                JOIN sys.databases d ON d.name=h.destination_database_name
                WHERE d.name=%s ORDER BY h.restore_history_id DESC''', (s['target'],))
            h = s['header']
            require(row['guid'].lower() == h['BackupSetGUID'].lower() and not row['is_trustworthy_on']
                    and row['state_desc'] == 'ONLINE' and row['compatibility_level'] == h['CompatibilityLevel']
                    and row['collation_name'] == h['Collation'], 'restored set differs from report')
    return dbs


def csv_file(path, rows):
    if not rows:
        return
    fields = list(dict.fromkeys(k for row in rows for k in row))
    with path.open('x', newline='', encoding='utf-8') as f:
        out = csv.DictWriter(f, fields, lineterminator='\n')
        out.writeheader()
        out.writerows(rows)


def safe_expression(value):
    if not value:
        return value
    # The full originals stay private. Release only the observed simple expressions.
    if (re.fullmatch(r"[()\s]*(?:-?\d+(?:\.\d+)?|getdate\(\)|N?'(?:xxx|none|NULL| |0)?')[()\s]*", value, re.I)
            or value == '([RentType] = 3 or ([RentType] = 2 or [RentType] = 1))'):
        return value
    return 'PRIVATE_EXPRESSION'


def mask_schemas(combined):
    """Keep IDs and joins, not user-derived schema names, in the reviewed projection.

    Run only after all DB reads. Never use these display aliases in a query.
    """
    aliases = {}
    for row in combined['schemas']:
        sid = int(row['schema_id'])
        if 4 < sid < 16384:
            tag = 'private_schema_' + str(sid)
            if row['name'] != '[private schema]':
                aliases[row['database'], row['name'].casefold()] = tag
            row['name'] = tag
    # Some procedures repeat the schema identity in their own names. Match
    # their metadata via (database, object_id), not a global substring edit.
    procedures = {}
    for row in combined.get('objects', []):
        schema = row['schema'].casefold()
        if ((row['database'], schema) in aliases and row.get('kind') == 'P'
                and row['name'].casefold().startswith(schema + '_')):
            key = row['database'], row['object_id']
            procedures[key] = 'private_procedure_' + str(row['object_id'])
    columns = {'objects': 'name', 'modules': 'name', 'module-uses': 'caller',
               'parameters': 'object', 'dependencies': 'caller'}
    for table, rows in combined.items():
        for row in rows:
            label = columns.get(table)
            key = row['database'], row.get('referencing_id' if table == 'dependencies' else 'object_id')
            if label and key in procedures:
                row[label] = procedures[key]
            for field in ('schema', 'referenced_schema_name'):
                value = row.get(field)
                if not value or value.casefold() in ('dbo', 'guest', 'sys', 'information_schema'):
                    continue
                db = row.get('referenced_database_name') or row['database']
                row[field] = aliases.get((db, value.casefold()), 'private_schema_unresolved')


def describe(c, m):
    if m['kind'] != 'P':
        # View columns, scalar return type, and trigger events are separate catalogs.
        return 'NOT_PROCEDURE', []
    try:
        rows = fetch(c, catalog.RESULTS, (m['object_id'],))
    except Exception as e:
        if not e.args or not isinstance(e.args[0], int):
            raise
        return 'DESCRIBE_ERROR_' + str(e.args[0]), []
    if not rows:
        return 'NO_FIRST_SET_DESCRIBED', []
    if rows[0]['error_type_desc']:
        return 'UNRESOLVED_' + rows[0]['error_type_desc'], []
    return 'FIRST_SET_DESCRIBED', [dict(object_id=m['object_id'], **r) for r in rows]


def extract_modules(c, db, data, private, started):
    entries = fetch(c, catalog.MODULES)
    ids = {x['object_id'] for x in data['objects'] if x['kind'] in ('V', 'P', 'FN', 'TR', 'TF', 'IF')}
    require(ids == {m['object_id'] for m in entries}, 'SQL module coverage mismatch')
    params = defaultdict(list)
    names = {x['name'].casefold(): x['name'] for x in data['objects']}
    for d in data['dependencies']:
        names.setdefault(d['referenced_entity_name'].casefold(), d['referenced_entity_name'])
    for p in data['parameters']:
        params[p['object_id']].append(p)
    data['modules'], data['module-uses'], data['result-columns'] = entries, [], []
    for m in entries:
        raw, sha = m.pop('body'), m.pop('sql_digest')
        oid = m['object_id']
        if raw is None:
            m['definition_status'] = 'DEFINITION_UNAVAILABLE'
            continue
        require(hashlib.sha256(raw).digest() == sha and len(raw) == m['bytes_utf16'], 'definition truncated')
        text = raw.decode('utf-16le')
        flags, leads = inspect_module(text, names)
        data['module-uses'].extend(dict(object_id=oid, caller=m['name'], **x) for x in leads)
        m.update(definition_status='EXACT_PRIVATE', sha256_utf16le=sha.hex(),
                 lexical_flags='|'.join(flags) or 'NONE_SEEN', parameter_rows=len(params[oid]))
        for p in params[oid]:
            p['lexical_default'] = parameter_default(text, p['name'])
        m['result_status'], columns = describe(c, m)
        data['result-columns'].extend(columns)
        # Do NOT publish free-form code/comments or literals to a log/report.
        # One original definition per restricted script, outside the checkout.
        header = (f"-- {db}.{m['schema']}.{m['name']} | {started} | {VERSION}\r\n"
                  f"SET ANSI_NULLS {'ON' if m['uses_ansi_nulls'] else 'OFF'}\r\nGO\r\n"
                  f"SET QUOTED_IDENTIFIER {'ON' if m['uses_quoted_identifier'] else 'OFF'}\r\nGO\r\n")
        path = private / f'{oid}.sql'
        prefix, suffix = b'\xff\xfe' + header.encode('utf-16le'), '\r\nGO\r\n'.encode('utf-16le')
        with path.open('xb') as f:
            f.write(prefix + raw + suffix)
        require(path.read_bytes() == prefix + raw + suffix, 'private script read-back failed')


def selection(db, table):
    if table['schema'] == 'dbo':
        name = table['name']
        if ((db == 'SRO_VT_SHARD' and name in ALLOW)
                or (db == 'SRO_VT_ACCOUNT' and name == '_RefCountryNameAndCode')):
            return FULL, 'Reviewed static extract scope; restricted copy only'
        if name in ('_RefLatestItemSerial', '_RefShardContentConfig', 'Tab_RefSpawnToolVersion'):
            return RETAIN, 'Serial/configuration/version state; not approved as static export'
    return REDACT, 'Operational, identifying or unclassified; aggregate statistics only'


def export_reference(c, path, table, cols, n):
    # Preserve text octets (including trailing padding), SQL NULL and column
    # order. Large textual values are NOT passed through the driver as strings.
    fields = []
    for col in cols:
        ident = quoted(col['name'])
        if col['sql_type'] in ('varchar', 'nvarchar', 'char', 'nchar'):
            ident = 'CONVERT(varbinary(max),' + ident + ')'
        fields.append(ident)
    with c.cursor() as cur:
        cur.execute('SELECT ' + ','.join(fields) + ' FROM ' + table)
        # Sort encodings; this also covers tables with no key and preserves multiplicity.
        lines = sorted((json.dumps([x.hex() if isinstance(x, bytes) else x for x in row],
                                   separators=(',', ':'), allow_nan=False, default=str) + '\n').encode()
                       for row in cur)
    require(len(lines) == n, 'reference export count differs from COUNT_BIG')
    digest = hashlib.sha256()
    with path.open('xb') as f, gzip.GzipFile(filename='', fileobj=f, mode='wb', mtime=0, compresslevel=4) as z:
        for line in lines:
            digest.update(line)
            z.write(line)
    verified = hashlib.sha256()
    with gzip.open(path, 'rb') as z:
        for line in lines:
            read = z.readline()
            require(read == line, 'reference read-back differs')
            verified.update(read)
        require(not z.read(1) and digest.digest() == verified.digest(), 'archive mismatch')
    return digest.hexdigest()


def profile(c, db, data, private):
    cols = defaultdict(list)
    keys = defaultdict(lambda: defaultdict(list))
    for col in data['columns']:
        if col['kind'] == 'U':
            cols[col['object_id']].append(col)
    for x in data['index-members']:
        if x['key_ordinal']:
            keys[x['object_id']][x['index_id']].append((x['key_ordinal'], x['name']))
    data['key-profile'], data['service-counts'] = [], []
    for t in data['tables']:
        oid = t['object_id']
        table = quoted(t['schema']) + '.' + quoted(t['name'])
        require(cols[oid] and not t['is_external'] and not any(x['is_computed'] for x in cols[oid]),
                'review computed or external columns before reading data')
        # Do not substitute partition metadata (especially after CHECKDB 2508).
        aggregates = [f"COUNT_BIG(*)-COUNT_BIG({quoted(x['name'])}) AS n{i}" for i, x in enumerate(cols[oid])]
        counts, = fetch(c, 'SELECT COUNT_BIG(*) AS n,' + ','.join(aggregates) + ' FROM ' + table)
        n = counts['n']
        for i, x in enumerate(cols[oid]):
            nulls = counts['n' + str(i)]
            require(0 <= nulls <= n and (not nulls or x['is_nullable']), 'null reconciliation failed')
            x['null_count'] = nulls
            x['null_pct'] = round(nulls * 100 / n, 5) if n else 'EMPTY'
        for idx, fields in keys[oid].items():
            group = ','.join(quoted(name) for _, name in sorted(fields))
            dist, = fetch(c, 'SELECT COUNT_BIG(*) AS groups_including_null, MAX(n) AS max_multiplicity,'
                          ' SUM(n) AS reconciled, COUNT_BIG(CASE WHEN n>1 THEN 1 END) AS repeated_groups'
                          ' FROM (SELECT COUNT_BIG(*) AS n FROM ' + table + ' GROUP BY ' + group + ') q')
            require((dist.pop('reconciled') or 0) == n, 'group count mismatch')
            data['key-profile'].append(dict(object_id=oid, index_id=idx, **dist))
        state, reason = selection(db, t)
        t.update(rows_exact=n, column_count=len(cols[oid]), extraction=state, reason=reason,
                 location='isolated restore', verification='COUNT_AND_NULL_PROFILE_PASS')
        if state == FULL:
            p = private / f'{oid}.jsonl.gz'
            digest = export_reference(c, p, table, cols[oid], n)
            t.update(location=f'private/{db}/{p.name}', sha256_uncompressed=digest,
                     verification='COUNT_AND_NULL_PROFILE_AND_BYTE_READBACK_PASS')
            if any(x['name']=='Service' and x['sql_type'] in ('tinyint', 'int', 'smallint', 'bit') for x in cols[oid]):
                hist = fetch(c, f'SELECT Service, COUNT_BIG(*) AS n FROM {table} GROUP BY Service ORDER BY Service')
                require(sum(x['n'] for x in hist) == n, 'service histogram mismatch')
                data['service-counts'].extend(dict(object_id=oid, name=t['name'], **x) for x in hist)
        require(n == fetch(c, 'SELECT COUNT_BIG(*) AS n FROM ' + table)[0]['n'], 'table count changed')
    require(set(cols) == {t['object_id'] for t in data['tables']}, 'incomplete table coverage')


def run(connect, report, out):
    dbs = validate_restores(connect, report)
    require(out.resolve().parent == Path('/reports') and not out.is_symlink(), 'restricted lab output only')
    out.mkdir(mode=0o700, exist_ok=False)
    public = out / 'catalog'
    public.mkdir(mode=0o700)
    summary = dict(version=VERSION, checkout=report['checkout'], start_utc=now(), databases={})
    combined = defaultdict(list)
    for db, restored in dbs.items():
        print('Inspecting', db, flush=True)
        private = out / 'private' / db
        private.mkdir(mode=0o700, parents=True)
        with connect(restored) as c:
            require(fetch(c, 'SELECT DB_NAME() AS db')[0]['db'] == restored, 'wrong DB')
            data = {k: fetch(c, sql) for k, sql in catalog.QUERIES.items()}
            special = {k: fetch(c, 'SELECT COUNT_BIG(*) AS n FROM sys.' + q)[0]['n']
                       for k, q in catalog.SPECIAL.items()}
            require(not any(special.values()), 'special object review required')
            json_file(private/'structural.json', data)
            for k in ('columns', 'defaults', 'checks', 'indexes'):
                for x in data[k]:
                    for field in ('computed_expression', 'expression'):
                        if field in x:
                            x[field] = safe_expression(x[field])
            extract_modules(c, db, data, private, summary['start_utc'])
            print('Modules:', len(data['modules']), 'Profiling tables:', len(data['tables']), flush=True)
            profile(c, db, data, private)
            summary['databases'][db] = dict(special_counts=special, catalog_rows={k: len(v) for k, v in data.items()},
                object_types=Counter(x['kind'] for x in data['objects']),
                exact_table_rows=sum(x['rows_exact'] for x in data['tables']),
                export_tables=Counter(x['extraction'] for x in data['tables']),
                exported_rows=sum(x['rows_exact'] for x in data['tables'] if x['extraction']==FULL),
                module_status=Counter(x['definition_status'] for x in data['modules']),
                result_status=Counter(x.get('result_status') for x in data['modules']))
            for name, rows in data.items():
                combined[name].extend(dict(database=db, **row) for row in rows)
    mask_schemas(combined)
    for name, rows in combined.items():
        csv_file(public / (name + '.csv'), rows)
    summary['end_utc'] = now()
    json_file(public/'summary.json', summary)
    print('Completed read-only catalog and restricted extracts. Review before publication.')


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('report', type=Path)
    p.add_argument('output', type=Path)
    p.add_argument('--login', required=True)
    args = p.parse_args()
    os.umask(0o077)
    run(local_client(args.login), json.loads(args.report.read_text(encoding='utf-8')), args.output)
