"""Validate the impact records and render their compact delivery view. Offline only."""
import argparse
import csv
from collections import Counter
from graphlib import TopologicalSorter, CycleError
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[2]
DOCS = ROOT / 'docs/native-intelligence'
INPUTS = DOCS / 'phase0/features'
OUTPUT = DOCS / 'FEATURE-DELIVERY-MATRIX.md'
PROJECTS = {
    'GS': 'SilkroadOnline/Server/SR_GameServer', 'SM': 'SilkroadOnline/Server/SR_ShardManager',
    'SC': 'SilkroadOnline/Server/ServerCommon', 'CL': 'SilkroadOnline/Client/client',
    'FW': 'JMX_ServerFramework/ServerFramework', 'CS': 'JMX_CommonServers',
    'SMC': 'JMX_CommonServers/Tools/ServiceManager/SMC', 'BL': 'JMX_Library/BSLib',
    'BS': 'JMX_Library/BSNet', 'GFX': 'JMX_Library/gfx/GFXFileManager', 'NAV': 'JMX_Library/NavMesh_new',
}
NA, BLOCK = 'NOT APPLICABLE', 'BLOCKED'
STATES = {'PASS': 'P', 'FAIL': 'F', BLOCK: 'B', NA: 'N'}
SOURCES = {'EXISTS_AND_VERIFIED', 'EXISTS_BUT_INCOMPLETE', 'EXISTS_BUT_BROKEN',
           'NOT_IMPLEMENTED', 'REQUIRES_REFERENCE_VERIFICATION', 'NOT_REQUIRED_WITH_JUSTIFICATION'}
MODES = {'RESTART_REQUIRED': 'restart', 'REQUIRES_IMPLEMENTATION': 'unproved',
         'RELOAD_REQUIRED': 'reload', 'LIVE_SAFE': 'live', 'LIVE_VALIDATED': 'validated',
         'UNSUPPORTED': 'unsupported', NA: 'N'}


def require(value, reason):
    if not value:
        raise ValueError(reason)


def read(path):
    with path.open(encoding='utf-8', newline='') as stream:
        return list(csv.DictReader(stream))


def files(value):
    if value not in (NA, BLOCK):
        for name in value.split(';'):
            key, _, tail = name.partition('/')
            path = Path(PROJECTS[key]) / tail if key in PROJECTS else Path(name)
            require(not path.is_absolute() and '..' not in path.parts and (ROOT / path).is_file(),
                    f'unknown source {name}')
            yield name


def validate(rows, actions):
    ids = {r['FeatureID'] for r in rows}
    require(len(ids) == len(rows), 'duplicate feature ID')
    prior = (DOCS / '25-FEATURE-CATALOG.md').read_text(encoding='utf-8')
    for name in re.findall(r'^\| `([A-Z]+-\d+)` \|', prior, re.MULTILINE):
        require(name in ids, f'missing catalog ID {name}')
    objects = {'.'.join((r['database'].removeprefix('SRO_VT_'), r['schema'], r['name'])): r['kind']
               for r in read(DOCS / 'phase0/database/catalog/objects.csv')}
    deps = {}
    allowed_db = {'REUSE_EXISTING_OBJECTS', 'EXTEND_EXISTING_OBJECTS', 'ADD_NEW_OBJECTS',
                  'NO_DATABASE_CHANGE', 'BLOCKED_PENDING_DATABASE_EVIDENCE'}
    allowed_resources = {'NO_CLIENT_RESOURCE_REQUIRED', 'BLOCKED_PENDING_RESOURCE_EVIDENCE',
                         'REUSE_EXISTING_PK2_RESOURCE', 'EXTEND_EXISTING_PK2_RESOURCE',
                         'ADD_NEW_PKG2_RESOURCE', 'SOURCE_CODE_ONLY_NO_NEW_RESOURCE'}
    for r in rows:
        fid = r['FeatureID']
        require(None not in r and all(x and x.strip() and '\n' not in x for x in r.values()),
                f'{fid}: malformed record or empty field')
        require(re.fullmatch(r'[A-Z]+-\d{3}', fid), f'invalid ID {fid}')
        require(r['Status'] in STATES and r['SourceStatus'] in SOURCES and r['LiveReload'] in MODES,
                f'{fid}: invalid classification')
        require(r['DBImpactConclusion'] in allowed_db and r['ResourceConclusion'] in allowed_resources,
                f'{fid}: review the impact classification')
        for name in ('ServerRuntime', 'ProtocolChanges', 'CPMModule', 'InGameUIModule', 'MediaText', 'DDJ', 'TestResult'):
            require(r[name].split(':')[0] in STATES, f'{fid}: invalid layer {name}')
        for key in ('ServerSources', 'ClientSources'):
            list(files(r[key]))
        for key in ('Documentation', 'Evidence'):
            doc = (DOCS / r[key]).resolve()
            require(doc.is_relative_to(DOCS) and doc.is_file(), f'{fid}: missing {key}')
        for key, kind in (('DatabaseObjects', 'U'), ('SPs', 'P'), ('Triggers', 'TR')):
            for item in r[key].split(';'):
                if item in (NA, BLOCK) or (key == 'DatabaseObjects' and item in ('LOG', 'ACCOUNT', 'SHARD')):
                    continue
                require(objects.get(item) == kind, f'{fid}: missing or wrong object type: {item}')
        deps[fid] = [] if r['Dependencies'] == NA else r['Dependencies'].split(';')
        require(set(deps[fid]) <= ids, f'{fid}: unknown prerequisite')
        if r['Status'] == 'PASS':
            require(r['SourceStatus'] == 'EXISTS_AND_VERIFIED' and r['TestResult'].startswith('PASS')
                    and not any(BLOCK in field or field.startswith('FAIL') for field in r.values()),
                    f'{fid}: incomplete evidence cannot pass')
    try:
        list(TopologicalSorter(deps).static_order())
    except CycleError as error:
        raise ValueError(f'circular prerequisite: {error.args[1]}') from error
    action_ids = {r['FeatureID'] for r in actions}
    require(len(actions) == len(action_ids) and action_ids == {i for i in ids if i.startswith('LIVE')
                                                            and not i.startswith('LIVE-')}, 'action coverage drift')
    legacy = [int(a['LegacyActionID']) for a in actions if a['LegacyActionID'] != NA]
    require(sorted(legacy) == list(range(1, 20)), 'missing or duplicate legacy action')
    spec = (ROOT / 'AGENT.md').read_text(encoding='utf-8').splitlines()
    features = {r['FeatureID']: r for r in rows}
    for a in actions:
        fid = a['FeatureID']
        require(fid == a['NewFeatureID'] and None not in a and all(a.values()), 'invalid action record')
        r = features[fid]
        require(r['Permissions'] == a['Permission'] and r['Audit'] == a['Audit'],
                f'{fid}: inconsistent authorization or audit')
        execution_class = {'REQUIRES_IMPLEMENTATION': 'REQUIRES_SOURCE_IMPLEMENTATION',
                           'RELOAD_REQUIRED': 'SAFE_RELOAD_REQUIRED'}.get(r['LiveReload'], r['LiveReload'])
        require(a['ExecutionClass'] == execution_class, f'{fid}: inconsistent execution class')
        line = int(a['SourceLine'])
        require(0 < line <= len(spec) and re.fullmatch(r'\d+\. ' + re.escape(a['Description']), spec[line-1]),
                f'{fid}: check the referenced requirement')
        if a['LegacyActionID'] != NA:
            number = int(a['LegacyActionID'])
            require(spec[6967 + number] == f"{number}. {a['LegacyConcept']}.",
                    f'{fid}: check the legacy concept')


def lead(value):
    if value in (NA, BLOCK):
        return STATES[value]
    parts = value.split(';')
    result = parts[0].split('.')[-1] if '.dbo.' in parts[0] else parts[0]
    return '`' + result + '`' + (f' +{len(parts)-1}' if len(parts) > 1 else '')


def layer(value):
    return STATES[value.split(':')[0]]


def domains(rows):
    # Pin the three differently formatted blocks in the existing AGENT specification.
    # A changed outline must be reviewed, not silently attributed to a nearby ID.
    lines = (ROOT / 'AGENT.md').read_text(encoding='utf-8').splitlines()
    out = ['## Specification coverage', '',
           'The links below retain all original requirements, including untriaged bullets. '
           'Domain coverage does not imply one-to-one feature coverage. Earlier standalone management text is superseded by native SMC.', '',
           '| Domain | Specification section | Impact rows |', '|---|---|---|']
    sections = {}
    for first, last, marks, low, high in ((2271, 3166, '##', 1, 35), (3277, 3779, '#', 36, 41),
                                           (5785, 5990, '###', 42, 53)):
        heads = []
        for number in range(first, last + 1):
            m = re.match(marks + r' (\d+)\. (.+)', lines[number - 1])
            if m:
                heads.append((int(m[1]), number, m[2]))
        require([n for n, _, _ in heads] == list(range(low, high + 1)), 'review AGENT section boundaries')
        for i, (n, number, title) in enumerate(heads):
            end = heads[i+1][1] - 1 if i+1 < len(heads) else last
            sections[n] = (number, end, title)
    counts = Counter(int(r['Domain']) for r in rows)
    require(counts.keys() == sections.keys(), 'missing or unknown domain')
    for n, (start, end, title) in sections.items():
        out.append(f'| {n} | [{title}](../../AGENT.md#L{start}-L{end}) | {counts[n]} |')
    return out


def render(rows):
    count = Counter(r['Status'] for r in rows)
    out = ['# vSRO 1.188 · feature delivery matrix', '',
           '**Review increment, not a release.** Only `QA-001` is a passing diagnostic, not a passing gameplay feature. '
           '`CHAR-005` works in the native regression; acceptance still needs Windows and a real disposable farm. '
           'Existing catalog names are retained as identifiers, not verification of their claims.', '',
           f"{len(rows)} records: **{count['PASS']} PASS · {count['FAIL']} FAIL · {count[BLOCK]} BLOCKED**. "
           'These are review units, not a count of implemented features. No production deployment.', '',
           '[Source and layer details](phase0/features/impact.csv) · [scope and ID policy](phase0/features/README.md) · '
           '[action scopes](phase0/features/actions.csv) · [tests](TEST-REPORT.md) · [handover](phase0/HANDOVER.md)', '',
           '* **P** = PASS, **F** = FAIL, **B** = BLOCKED, **N** = NOT APPLICABLE. Layer codes are in header order. '
           'A file, table or packet is an inspection lead, not proof of working integration. `+n` counts further leads in the linked row.',
           '* **SQL** shows table lead, procedure lead and trigger state. **Wire** is a compatibility/change gate, not the existence of messages. '
           '**UI** is the in-game surface. **SMC** means native SMC. Permissions are requirements, not grants. '
           'Unproved reload means no live apply authorized.',
           '* Follow an ID to the complete impact row, including DB and resource conclusions, protocol leads, permissions, audit, dependencies and acceptance test. '
           'Follow status to supporting documentation. Rebuild this view with `python3 -IB tools/phase0/matrix.py --write`.', '']
    sections = {'CORE-001': 'Inherited native capabilities · acceptance review',
                'CHAR-005': 'This increment', 'CHAR-006': 'Character ownership, gameplay and automation queue',
                'CFG-001': 'World, operations and client queue', 'LIVEP-001': 'Requested player actions',
                'LIVEW-001': 'Requested world actions', 'LIVER-001': 'Requested rule changes',
                'LIVEO-001': 'Requested service operations'}
    for n, r in enumerate(rows, 2):
        fid = r['FeatureID']
        if fid in sections:
            out += ['## ' + sections[fid], '',
                    '| ID · domain | Review unit | Source · client | Run / wire / SMC | UI / text / DDJ | SQL: tables · SP · trigger | Permission · reload | Tests | Status · limit |',
                    '|---|---|---|---|---|---|---|---|---|']
        fields = [f"[{fid}](phase0/features/impact.csv#L{n}) · {r['Domain']}", r['FeatureName'],
                  ' · '.join(lead(r[k]) for k in ('ServerSources', 'ClientSources')),
                  '/'.join(layer(r[k]) for k in ('ServerRuntime', 'ProtocolChanges', 'CPMModule')),
                  '/'.join(layer(r[k]) for k in ('InGameUIModule', 'MediaText', 'DDJ')),
                  ' · '.join(lead(r[k]) for k in ('DatabaseObjects', 'SPs', 'Triggers')),
                  ('Scoped approval' if r['Permissions'].startswith('Separate grant:') else r['Permissions'])
                  + ' · ' + MODES[r['LiveReload']], r['TestResult'] if r['TestResult'] != BLOCK else 'B',
                  f"[{r['Status']}]({r['Evidence']}) · {r['Blockers']}"]
        out.append('| ' + ' | '.join(x.replace('|', '\\|') for x in fields) + ' |')
        if n != len(rows) + 1 and rows[n-1]['FeatureID'] in sections:
            out.append('')
    out.extend([''] + domains(rows))
    return '\n'.join(out) + '\n'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true', help='replace the compact delivery view after validation')
    args = parser.parse_args()
    rows, actions = read(INPUTS / 'impact.csv'), read(INPUTS / 'actions.csv')
    validate(rows, actions)
    data = render(rows)
    if args.write:
        OUTPUT.write_text(data, encoding='utf-8', newline='\n')
    require(OUTPUT.read_text(encoding='utf-8') == data, 'delivery view stale; review CSV then use --write')
    print(f'{len(rows)} feature records, {len(actions)} action scopes; dependency and delivery checks passed')


if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError, KeyError) as e:
        sys.exit(str(e))
