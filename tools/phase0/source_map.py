"""Join first-party C/C++ evidence to the actual SQL catalog, without executing game code.

Regenerate into a fresh folder. No SQL text, user values, format arguments,
connection options or secrets are copied. Review hits before assigning usage.
"""
import argparse
from collections import Counter, defaultdict
import csv
from pathlib import Path
import re

from cpp_index import sources
from sql_audit import json_file, require
from sql_extract import csv_file
from sql_tokens import references, stripped

FIRST = 'SilkroadOnline/Server/ServerCommon/'
RECORD = re.compile(r'^SR_IMPLEMENT_RECORD(?:_RTC)?\(\s*(\w+),\s*(\w+),\s*(?:&[\w:]+,\s*)?"([A-Za-z_0-9]*)"', re.M)
ARRAY = re.compile(r'^static const SHARD_TABLE_DEF (s_a\w+)\[\]', re.M)
SLOT = re.compile(r'SHARD_TABLE\((\w+),\s*(0x\w+|\d+),\s*(\w+),\s*(\w+)\)')
SLOT_USE = re.compile(r'\b(GetTable|GetLogTable|GetRefTable)\(\s*(0x[\da-fA-F]+|[0-9]+)\s*\)')
DATABASE_API = re.compile(r'\b(SQL(?:ExecDirect|Execute|DriverConnect|Connect|BindParameter|Prepare|BindCol|'
                          r'EndTran|Transact|Fetch|GetData|SetConnectAttr|Disconnect)[AW]?|'
                          r'CDBQuery|CDatabase|CDBSessionMgr|CDBTable|ExecDirect(?:WithReturnValue)?|'
                          r'SelectByKey|RegisterTable|ExecuteFormat|GetLogSession|GetRefTable)\b')
FORMAT = re.compile(r'%(?!%)[+\-# 0]*\d*\.?\d*(?:I64|ll|h|l|z)?[diuoxXfFeEgGaAcCsSp]')
SQL = re.compile(r'^\s*(?:\{\s*(?:\?\s*=\s*)?call\b|(?:exec(?:ute)?|select|update|insert|delete|'
                 r'merge|truncate|declare|begin\s+tran\w*|set\s+nocount|with\s+[\w\[\]]+\s+as)\s+)', re.I)
DYNAMIC = re.compile(r'\b(?:from|join|update|into|exec(?:ute)?|call)\s+(?:[\w.\[\]]*)%[\w.]*s\b', re.I)


def read(path):
    with path.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


def key(r):
    return r['database'], r['object_id']


def label(o):
    return '.'.join([o['database'], o['schema'], o['name']])


def qualified(hits):
    return '|'.join(label(o) for o in hits) or 'UNRESOLVED'


def relation_candidates(db, objects, table):
    return [o for o in objects.get(table.casefold(), []) if o['database'] == db and o['kind']=='U']


def table_index(root, objects):
    records = {}
    for name in ('RefRecords', 'InstanceRecords'):
        path = FIRST + name + '.cpp'
        text = (root/path).read_text(encoding='utf-8-sig')
        for m in RECORD.finditer(text):
            records[m[1]] = dict(record=m[1], base=m[2], literal=m[3], definition=path,
                                 definition_line=text.count('\n', 0, m.start())+1)
    path = FIRST+'ShardDB.cpp'
    text = (root/path).read_text(encoding='utf-8-sig')
    rows, mapping = [], {}
    for a in ARRAY.finditer(text):
        entry = a[1]
        scope = 'ref' if 'Ref' in entry else 'log' if 'Log' in entry else 'instance'
        db = 'SRO_VT_LOG' if scope=='log' else 'SRO_VT_SHARD'
        modes = {'s_aRefClimate': '12', 's_aRefAll': '2', 's_aRefMode1': '1',
                 's_aInstanceCommon': '123', 's_aInstanceMode2': '2', 's_aInstanceMode1': '1',
                 's_aInstanceMode3': '3', 's_aLogMode1': '1'}[entry]
        for m in SLOT.finditer(text, a.end(), text.index('};', a.end())):
            rec, number = records[m[1]], int(m[2], 0)
            hits = relation_candidates(db, objects, rec['literal'])
            row = dict(**rec, registration=path, registration_line=1+text.count('\n', 0, m.start()),
                       array=entry, scope=scope, modes=modes, slot=number, thread_flag=m[3],
                       describe_flag=m[4], name_match=qualified(hits))
            rows.append(row)
            for mode in modes:
                require((scope, mode, number) not in mapping, 'duplicate slot in one mode')
                mapping[scope, mode, number] = row
    return rows, records, mapping


def column_map(root, cat, registrations):
    by_name = {r['record']:r for r in registrations if r['scope']!='ref'}
    cols = defaultdict(dict)
    for c in read(cat/'columns.csv'):
        if c['kind'] == 'U':
            full = '.'.join((c['database'], c['schema'], c['object']))
            cols[full][c['name'].casefold()] = c
    text = (root / FIRST / 'InstanceRecords.cpp').read_text(encoding='utf-8-sig')
    for m in re.finditer(r'static const DBRecordColumnDef s_aColumns(\w+)\[\]\s*=\s*\{(.*?)\};', text, re.S):
        name = m[1]
        tab = by_name[name]['name_match']
        dbcols = cols[tab]
        found = set()
        for cm in re.finditer(r'\{\s*"(\w+)",\s*(\d+),\s*FIELD_OFFSET\(\w+,\s*([\w.\[\]]+)\),\s*(\d+)', m[2]):
            col = cm[1] + (cm[2] if cm[2] != '0' else '')
            dbcol = dbcols.get(col.casefold())
            found.add(col.casefold())
            yield dict(record=name, table=tab, source_line=1+text.count('\n', 0, m.start(2)+cm.start()),
                       field=cm[3], group=cm[4], source_column=col,
                       sql_column=dbcol['name'] if dbcol else 'REVIEW',
                       ordinal=dbcol['column_id'] if dbcol else '',
                       evidence='NAME_ONLY' if dbcol else 'SOURCE_ONLY')
        for col in sorted(dbcols.keys()-found):
            yield dict(record=name, table=tab, source_line='', field='', group='', source_column='',
                       sql_column=dbcols[col]['name'], ordinal=dbcols[col]['column_id'], evidence='NOT_IN_STATIC_ARRAY')


def statement_parts(src, objects):
    for pos, end, value in src.strings:
        if not value or len(value)>32768:
            continue
        upper = value.lstrip().upper()
        if upper[:1] not in '{SDEIUMTBW_':
            continue
        loc = src.location(pos)
        if value.casefold() in objects:
            if src.path in (FIRST+'ShardDB.cpp', FIRST+'RefRecords.cpp', FIRST+'InstanceRecords.cpp'):
                continue  # registration/index and SQL keyword list are not calls
            yield dict(**loc, operation='UNKNOWN', token=value, match=qualified(objects[value.casefold()]),
                       evidence='IDENTIFIER_LITERAL', format_slots=0, odbc_markers=0)
            continue
        if not SQL.search(value):
            continue
        # Skip diagnostics that echo the form of a query.
        context = src.code[max(0, pos-110):pos]
        if re.search(r'(?:LogPrintf|BSMessageBoxPrintf|BSAssertDialog|LogError|printf)\s*\([^()]*$', context):
            continue
        statement = re.sub(r'\\[trn]', ' ', value)
        clean = stripped(statement)
        base = dict(**loc, format_slots=len(FORMAT.findall(statement)), odbc_markers=statement.count('?'))
        seen = set()
        for _, op, parts in references(clean):
            name = parts[-1]
            choices = objects.get(name.casefold(), [])
            if src.project != 'CertificationServer' and not choices and not re.fullmatch(r'(?:_|[a-zA-Z]{2,20}_)[a-zA-Z0-9_]+', name):
                continue
            if (name, op) in seen:
                continue
            seen.add((name, op))
            yield dict(**base, operation=op, token=name, match=qualified(choices), evidence='SQL_LITERAL')
        if DYNAMIC.search(clean) or (not seen and ('%' in clean or '?' in clean)):
            yield dict(**base, operation='UNKNOWN', token='UNBOUND', match='UNRESOLVED',
                       evidence='REVIEW_FORMAT_OR_FRAGMENT')


def slot_uses(src, mapping):
    modes = {'SR_GameServer': '2', 'SR_ShardManager': '1', 'ServerCommon': '12'}.get(src.project)
    if not modes:
        return
    for m in SLOT_USE.finditer(src.code):
        number = int(m[2], 0)
        scope = {'GetTable': 'instance', 'GetRefTable': 'ref', 'GetLogTable': 'log'}[m[1]]
        rows = [mapping[scope, mode, number] for mode in modes if (scope, mode, number) in mapping]
        if not rows:
            continue
        expr = src.code[max(0, m.start()-76):m.start()]
        receiver = 'SHARD_QUALIFIED' if re.search(r'(?:ShardDB|ShardDB\(\))\s*->\s*$', expr) else 'REVIEW_RECEIVER'
        after = re.match(r'\s*->\s*(\w+)\s*\(', src.code[m.end():m.end()+92])
        yield dict(**src.location(m.start()), scope=scope, slot=number, receiver=receiver,
                   member=after[1] if after else 'INDIRECT', record='|'.join(sorted(set(r['record'] for r in rows))),
                   name_match='|'.join(sorted(set(r['name_match'] for r in rows))))


def correlate(objects, data, calls, table_rows, uses):
    # A missing static edge is a review item, not a declaration of dead code.
    counts = defaultdict(Counter)
    for x in calls:
        col = x['evidence'] if x['evidence'] != 'SQL_LITERAL' else x['operation']
        for hit in x['match'].split('|'):
            counts[hit][col] += 1
    for x in table_rows:
        counts[x['name_match']]['registration'] += 1
    for x in uses:
        if x['receiver'] == 'SHARD_QUALIFIED':
            counts[x['name_match']]['slot_lead'] += 1
    index = {key(o): o for group in objects.values() for o in group}
    edges = Counter((r['database'],r['referenced_id']) for r in data['dependencies'] if r['referenced_id'])
    out = []
    for k, o in index.items():
        stat = counts[label(o)]
        parent = index.get((o['database'], o['parent_object_id']))
        category = 'UNVERIFIED'
        if o['kind'] == 'TR':
            category = 'TRIGGER_SIDE_EFFECT'
        elif not stat and not parent and not edges[k]:
            category = 'EXTERNAL_OR_UNKNOWN_OWNER'
        out.append(dict(database=o['database'], object_id=o['object_id'], qualified_name=label(o), kind=o['kind'],
                        parent=label(parent) if parent else '', incoming_bound_rows=edges[k],
                        read_tokens=stat['READ'], write_tokens=sum(stat[x] for x in ('INSERT','UPDATE','DELETE','MERGE')),
                        exec_tokens=stat['EXECUTE'], standalone_names=stat['IDENTIFIER_LITERAL'],
                        registrations=stat['registration'], slot_leads=stat['slot_lead'], review=category))
    return out


def unresolved(objects, deps):
    for r in deps:
        if r['referenced_id'] and not r['is_ambiguous']=='True':
            continue
        name = r['referenced_entity_name']
        dest = r['referenced_database_name'] or r['database']
        candidates = [o for o in objects.get(name.casefold(), []) if o['database'].casefold()==dest.casefold()]
        yield dict(database=r['database'], caller=r['caller'], object_id=r['referencing_id'],
                   target_database=dest, token=name, is_caller_dependent=r['is_caller_dependent'],
                   same_name_only=qualified(candidates), cross_database=bool(r['referenced_database_name']))


def run(root, cat, out):
    data = {f: read(cat/(f+'.csv')) for f in ('objects', 'dependencies')}
    objects = defaultdict(list)
    for row in data['objects']:
        objects[row['name'].casefold()].append(row)
    table_rows, records, mapping = table_index(root, objects)
    sql_calls, accesses, uses = [], [], []
    files = Counter()
    for src in sources(root):
        files[src.project] += 1
        sql_calls.extend(statement_parts(src, objects))
        uses.extend(slot_uses(src, mapping))
        for m in DATABASE_API.finditer(src.code):
            accesses.append(dict(**src.location(m.start()), api=m[1]))
    for row in sql_calls:
        row['binding_review'] = ('CERTIFICATION_BACKUP_MISSING' if row['project'] == 'CertificationServer'
                                 and row['token'] != '_GetSilkDataForGameServer'
                                 else 'WRONG_DB_FOR_CALL' if row['token'] == '_ExistsServiceOffRentItem'
                                 else 'REVIEW_DYNAMIC' if row['token'] == 'UNBOUND'
                                 else 'NO_NAME_MATCH' if row['match'] == 'UNRESOLVED'
                                 else 'MULTIPLE_NAME_MATCHES' if '|' in row['match'] else 'NAME_ONLY')
    out.mkdir(parents=True, exist_ok=False)
    csv_file(out/'sql-source.csv', sql_calls)
    csv_file(out/'database-api.csv', accesses)
    csv_file(out/'record-slots.csv', table_rows)
    csv_file(out/'slot-uses.csv', uses)
    csv_file(out/'instance-columns.csv', list(column_map(root, cat, table_rows)))
    csv_file(out/'object-review.csv', correlate(objects, data, sql_calls, table_rows, uses))
    csv_file(out/'unbound-dependencies.csv', list(unresolved(objects, data['dependencies'])))
    json_file(out/'scope.json', dict(source_count=sum(files.values()), by_project=files,
        record_macros=len(records), registrations=len(table_rows), records_not_in_arrays=sorted(set(records)-{r['record'] for r in table_rows}),
        slot_expressions=len(uses), direct_api_tokens=len(accesses), sql_leads=Counter(x['evidence'] for x in sql_calls)))


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('root', type=Path)
    p.add_argument('catalog', type=Path)
    p.add_argument('out', type=Path)
    args = p.parse_args()
    run(args.root, args.catalog, args.out)
