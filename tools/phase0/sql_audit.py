"""Isolated SQL Server 2022 Developer lab only. See README.md.

Only a newly created, local, empty developer instance named audit188 is eligible
for restores. Media are read-only *staged copies* named by digest. No option to
point this at an existing database, run arbitrary SQL, overwrite files or DROP.
"""
import argparse
import datetime as dt
import getpass
import hashlib
import json
import os
import tempfile
import warnings
from pathlib import Path
import re
import shutil

MEDIA = Path('/audit-media')
DATA = Path('/var/opt/mssql/audit')
LAB = 'audit188'
PORT = '15433'
HEADER = '''DatabaseName Position BackupType BackupTypeDescription BackupStartDate BackupFinishDate
BackupSetGUID FamilyGUID BindingID BackupSize CompressedBackupSize DatabaseVersion SoftwareVersionMajor
SoftwareVersionMinor SoftwareVersionBuild CompatibilityLevel Collation RecoveryModel Compressed
HasBackupChecksums IsDamaged IsCopyOnly HasIncompleteMetaData IsSnapshot EncryptorType KeyAlgorithm
FirstLSN LastLSN CheckpointLSN DatabaseBackupLSN DifferentialBaseLSN TimeZone'''.split()
FILE = '''LogicalName Type FileGroupName FileId Size MaxSize BackupSizeInBytes IsPresent'''.split()
LABEL = 'MediaSetId MediaFamilyId FamilyCount FamilySequenceNumber MediaSequenceNumber IsCompressed'.split()


def now():
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds')


def require(test, reason):
    if not test:
        raise ValueError(reason)


def quoted(name):
    require(isinstance(name, str) and 0 < len(name) <= 128 and '\x00' not in name, 'invalid identifier')
    return '[' + name.replace(']', ']]') + ']'


def project(row, keys):
    fields = {k.casefold(): v for k, v in row.items()}
    return {k: fields[k.casefold()] for k in keys if k.casefold() in fields}


def fetch(c, sql, values=None):
    with c.cursor(as_dict=True) as cur:
        cur.execute(sql, values)
        rows = []
        # In particular, consume trailing errors from VERIFYONLY / DBCC.
        while True:
            if cur.description:
                rows.extend(cur.fetchall())
            if not cur.nextset():
                break
        return rows


def json_file(path, value):
    with tempfile.NamedTemporaryFile('w', encoding='utf-8', dir=path.parent, delete=False) as f:
        tmp = Path(f.name)
        try:
            json.dump(value, f, indent=2, default=str, ensure_ascii=False)
            f.write('\n')
            f.flush()
            os.fsync(f.fileno())
            f.close()
            tmp.replace(path)
        finally:
            tmp.unlink(missing_ok=True)


def local_client(user):
    require(os.isatty(0), 'a private terminal is required for interactive use')
    import pymssql
    with warnings.catch_warnings():
        warnings.simplefilter('error', getpass.GetPassWarning)
        pw = getpass.getpass('Disposable lab password: ')
    def connect(db='master'):
        return pymssql.connect('127.0.0.1', user, pw, port=PORT, database=db,
                               login_timeout=8, timeout=600, autocommit=True,
                               charset='UTF-8', appname='OpenVSRO-Phase0-local')
    return connect


def check_lab(c, allowed=()):
    env, = fetch(c, """SELECT CONVERT(nvarchar(128),SERVERPROPERTY('MachineName')) AS host,
        CONVERT(nvarchar(128),SERVERPROPERTY('Edition')) AS edition,
        CONVERT(varchar(50),SERVERPROPERTY('ProductVersion')) AS version,
        CONVERT(varchar(50),CONNECTIONPROPERTY('local_net_address')) AS address,
        CONVERT(int,CONNECTIONPROPERTY('local_tcp_port')) AS port,
        IS_SRVROLEMEMBER('sysadmin') AS can_verify, DB_NAME() as current_db""")
    require(env['host'] == LAB and env['edition'].startswith('Developer Edition')
            and env['version'].startswith('16.') and env['address'] == '127.0.0.1'
            and env['port'] == int(PORT) and env['current_db'] == 'master'
            and env['can_verify'] == 1, 'not the dedicated, loopback-only SQL Server 2022 lab')
    dbs = {r['name'] for r in fetch(c, 'SELECT name FROM sys.databases WHERE database_id > 4')}
    require(dbs == set(allowed), 'unexpected databases on lab instance')
    return env


def staged_inputs(manifest):
    require(not manifest['coverage_issues'], 'unresolved discovery issues')
    items = [r for r in manifest['files'] if r['category'] == 'backup']
    require(items and len(set(r['media'] for r in items)) == len(items), 'empty or duplicate backup set of inputs')
    require({p.name for p in MEDIA.iterdir()} == {r['media'] for r in items}, 'staging inventory changed')
    for r in items:
        require(re.fullmatch('[a-f0-9]{64}', r['sha256']) and r['media'] == r['sha256'][:16] + '.bak',
                'unrecognized staged filename')
        path = MEDIA / r['media']
        require(not path.is_symlink() and path.is_file() and path.stat().st_size == r['bytes']
                and not (path.stat().st_mode & 0o222), 'expected read-only regular copy')
        with path.open('rb') as f:
            require(hashlib.file_digest(f, 'sha256').hexdigest() == r['sha256'], 'bad copy digest')
    return items


def target(sha, header):
    name, pos = header['DatabaseName'], header['Position']
    require(re.fullmatch(r'[A-Za-z0-9_]{1,64}', name) and re.fullmatch('[a-f0-9]{64}', sha),
            'nonstandard header requires review')
    require(isinstance(pos, int) and 0 < pos <= 32767, 'invalid backup position')
    return f'Audit188_{name}_P{pos:04}_{sha[:12]}'


def plan_moves(db, files):
    require(re.fullmatch(r'Audit188_[a-zA-Z0-9_]{1,64}_P[0-9]{4,5}_[a-f0-9]{12}', db), 'unsafe target')
    require({f['Type'] for f in files} == {'D', 'L'}, 'review missing or special file types')
    moves, args, ids = [], [], set()
    for f in files:
        idx, name = f['FileId'], f['LogicalName']
        require(isinstance(idx, int) and idx > 0 and idx not in ids, 'invalid or duplicate file id')
        require(f['IsPresent'] and not f['tde'] and int(f['Size']) > 0, 'missing, encrypted or empty file')
        require(re.fullmatch('[A-Za-z0-9_ .-]{1,128}', name), 'nonstandard logical filename')
        ids.add(idx)
        suffix = 'ldf' if f['Type'] == 'L' else ('mdf' if idx == 1 else 'ndf')
        dest = DATA / f'{db}_{idx}.{suffix}'
        require(not dest.exists() and not dest.is_symlink(), 'refused existing target file')
        f['audit_path'] = str(dest)
        moves.append('MOVE %s TO %s')
        args.extend([name, str(dest)])
    return ', '.join(moves), args


def review_set(s):
    h = s['header']
    require(s['label'].get('FamilyCount') == 1, 'striped media requires all families')
    require(h['BackupType'] == 1 and not h.get('IsSnapshot'), 'non-full backup requires reviewed restore chain')
    require(not any(h.get(k) for k in ('HasIncompleteMetaData', 'IsDamaged', 'EncryptorType', 'KeyAlgorithm')),
            'damaged, incomplete or encrypted backup; do not alter the input')
    require(h['SoftwareVersionMajor'] <= 16, 'newer engine required')
    require(h['CompatibilityLevel'] >= 100, 'compatibility change required; stop for review')
    return plan_moves(s['target'], s['files'])


def inspect(c, item):
    path = str(MEDIA / item['media'])
    label, = fetch(c, 'RESTORE LABELONLY FROM DISK = %s', (path,))
    headers = fetch(c, 'RESTORE HEADERONLY FROM DISK = %s', (path,))
    require(headers, 'no header records')
    for h in headers:
        entry = dict(source=item['path'], sha256=item['sha256'], bytes=item['bytes'],
                     label=project(label, LABEL), header=project(h, HEADER),
                     target=target(item['sha256'], h), verification='NOT_RUN',
                     restore='NOT_RUN', checkdb='NOT_RUN')
        files = fetch(c, 'RESTORE FILELISTONLY FROM DISK = %s WITH FILE = %s', (path, h['Position']))
        entry['files'] = [dict(**project(f, FILE), tde=f.get('TDEThumbprint') is not None) for f in files]
        yield entry


def check_integrity(c, s):
    # CHECKDB WITH TABLERESULTS reports consistency failures as result rows,
    # not necessarily exceptions. Do not confuse a successful restore with a
    # clean check, or issue server-suggested repair/update commands. Never
    # publish unrestricted DBCC messages (they can contain row values).
    db = s['target']
    rows = fetch(c, 'DBCC CHECKDB (' + quoted(db) + ') WITH NO_INFOMSGS, ALL_ERRORMSGS, TABLERESULTS')
    s['checkdb_diagnostic_rows'] = len(rows)
    s['checkdb'] = 'FAIL' if rows else 'PASS'
    s['diagnostics'] = []
    for r in rows:
        diag = project(r, ['Error', 'Level', 'State', 'ObjectId', 'IndexId', 'File', 'Page'])
        text = r.get('MessageText') or ''
        match = re.match(r'^The ([a-zA-Z -]+) data (RSVD|USED) page count for object "([a-zA-Z_0-9]+)"', text)
        if r['Error'] == 2508 and match:
            diag.update(storage=match[1], counter=match[2], table=match[3])
        summary = re.search(r'found (\d+) allocation errors and (\d+) consistency errors', text)
        if r['Error'] in (8989, 8990) and summary:
            diag.update(allocation_errors=int(summary[1]), consistency_errors=int(summary[2]))
        s['diagnostics'].append(diag)
    print(db, 'restored; CHECKDB', s['checkdb'], len(rows), 'diagnostic rows')


def process(c, manifest, out, restore=False):
    """Inspect *every* header first. No restore until all sets have verified."""
    items = staged_inputs(manifest)
    result = dict(checkout=manifest['checkout'], start_utc=now(), engine=check_lab(c), sets=[])
    require(not out.exists(), 'use a fresh report path for this run')
    if restore:
        require(DATA.is_dir() and not DATA.is_symlink() and not list(DATA.iterdir()), 'use an empty lab data folder')
    plans = {}
    try:
        for r in items:
            result['sets'].extend(inspect(c, r))
        for s in result['sets']:
            db = s['target']
            require(db not in plans, 'duplicate target')
            moves, args = review_set(s)
            statement = ' FROM DISK = %s WITH FILE = %s, ' + moves
            if s['header']['HasBackupChecksums']:
                statement += ', CHECKSUM'
            params = (str(MEDIA / (s['sha256'][:16] + '.bak')), s['header']['Position'], *args)
            plans[db] = (statement, params)
            s['verification'] = 'STARTED_NOT_CONFIRMED'
            fetch(c, 'RESTORE VERIFYONLY' + statement, params)
            s['verification'] = 'PASS'
            print(db, 'verified')
        if restore:
            required = sum(int(f['Size']) for s in result['sets'] for f in s['files'])
            require(shutil.disk_usage(DATA).free > required + 2 * (1 << 30), 'inadequate lab space')
            done = set()
            for s in result['sets']:
                db = s['target']
                check_lab(c, done)
                statement, params = plans[db]
                s['restore'] = 'STARTED_NOT_CONFIRMED'
                json_file(out, result)
                fetch(c, 'RESTORE DATABASE ' + quoted(db) + statement + ', RECOVERY', params)
                done.add(db)
                props, = fetch(c, '''SELECT name, state_desc, compatibility_level, collation_name,
                    recovery_model_desc, page_verify_option_desc, is_read_only, is_trustworthy_on,
                    is_broker_enabled, is_db_chaining_on, is_auto_close_on, is_auto_shrink_on,
                    is_read_committed_snapshot_on, user_access_desc FROM sys.databases WHERE name=%s''', (db,))
                s['properties'] = props
                require(props['state_desc'] == 'ONLINE' and not props['is_trustworthy_on']
                        and props['collation_name'] == s['header']['Collation']
                        and props['compatibility_level'] == s['header']['CompatibilityLevel'], 'unexpected database state')
                files = fetch(c, 'SELECT physical_name FROM sys.master_files WHERE database_id=DB_ID(%s)', (db,))
                require({f['physical_name'] for f in files} == {f['audit_path'] for f in s['files']}, 'MOVE mismatch')
                s['restore'] = 'PASS'
                s['checkdb'] = 'STARTED_NOT_CONFIRMED'
                check_integrity(c, s)
            check_lab(c, done)
        staged_inputs(manifest)
        result['inputs_rehashed'] = True
    finally:
        result['end_utc'] = now()
        json_file(out, result)
    return result


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('manifest', type=Path)
    p.add_argument('output', type=Path)
    p.add_argument('--login', required=True, help='lab login only; password is prompted, not a command argument')
    p.add_argument('--restore-empty-lab', action='store_true', help='also restore to new Audit188_ names and check integrity')
    args = p.parse_args()
    with local_client(args.login)() as db:
        result = process(db, json.loads(args.manifest.read_text(encoding='utf-8')), args.output, args.restore_empty_lab)
    if any(s['checkdb'] == 'FAIL' for s in result['sets']):
        raise SystemExit(2)  # retain the reports; never continue to gameplay or migrations
