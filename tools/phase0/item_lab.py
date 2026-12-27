"""Preflight and run the Linux ItemWire --lab probe. No database setup or privilege grants.

Run only in the separate disposable network namespace described in README.md.
This command refuses interactive input without a controlling terminal; do not
pass credentials in filenames, command arguments, logs or environment variables.
"""
import argparse
import csv
import getpass
import os
from pathlib import Path
import re
import subprocess
import sys
import warnings

from sql_audit import fetch, require

SHARD = 'Test188_Shard_b4d85a043ebc'
LOG = 'Test188_Log_3f991e86b1dc'


def expected(path):
    with path.open(encoding='utf-8', newline='') as f:
        refs = {r['name_match'] for r in csv.DictReader(f) if r['scope'] == 'ref' and '2' in r['modes']}
    require(len(refs) == 123 and all(re.fullmatch(r'SRO_VT_SHARD\.dbo\.[A-Za-z_0-9]+', t) for t in refs),
            'unreviewed native table set')
    return {t.split('.')[-1] for t in refs}


def preflight(c, db, tables):
    env, = fetch(c, """SELECT DB_NAME() AS db, CONVERT(nvarchar(128),SERVERPROPERTY('MachineName')) AS host,
        CONVERT(varchar(50),SERVERPROPERTY('ProductVersion')) AS version,
        CONVERT(nvarchar(128),SERVERPROPERTY('Edition')) AS edition,
        CONVERT(varchar(50),CONNECTIONPROPERTY('local_net_address')) AS address,
        CONVERT(int,CONNECTIONPROPERTY('local_tcp_port')) AS port,
        IS_SRVROLEMEMBER('sysadmin') AS sa,IS_MEMBER('db_owner') AS owner,
        IS_MEMBER('db_datawriter') AS writer,IS_MEMBER('db_datareader') AS reader""")
    require(env['db'] == db and env['host'] == 'audit188' and env['version'].startswith('16.')
            and env['edition'].startswith('Developer Edition') and env['address'] == '127.0.0.1'
            and env['port'] == 15433 and all(env[k] == 0 for k in ('sa', 'owner', 'writer', 'reader')),
            'not the isolated test reader')
    rights = fetch(c, """SELECT name, SCHEMA_NAME(schema_id) AS sch,
        HAS_PERMS_BY_NAME(QUOTENAME(SCHEMA_NAME(schema_id))+N'.'+QUOTENAME(name),'OBJECT','SELECT') AS reads,
        HAS_PERMS_BY_NAME(QUOTENAME(SCHEMA_NAME(schema_id))+N'.'+QUOTENAME(name),'OBJECT','UPDATE') AS updates,
        HAS_PERMS_BY_NAME(QUOTENAME(SCHEMA_NAME(schema_id))+N'.'+QUOTENAME(name),'OBJECT','INSERT') AS inserts,
        HAS_PERMS_BY_NAME(QUOTENAME(SCHEMA_NAME(schema_id))+N'.'+QUOTENAME(name),'OBJECT','DELETE') AS deletes
        FROM sys.tables WHERE is_ms_shipped=0""")
    require({(t['sch'], t['name']) for t in rights if t['reads']} == {('dbo', t) for t in tables}
            and not any(t['updates'] or t['inserts'] or t['deletes'] for t in rights), 'unexpected table access')
    # This is a sanity check, not a replacement for a least-privilege grant review.
    if db == SHARD:
        require(fetch(c, 'SELECT COUNT_BIG(*) AS n FROM dbo._RefObjCommon')[0]['n'] == 35818, 'reference drift')


def run(exe, slots, user, secret):
    import pymssql
    require(all(re.fullmatch('[A-Za-z0-9]{16,63}', s) for s in (user, secret)), 'restricted lab format')
    require(sys.platform == 'linux' and exe.is_file() and not exe.is_symlink(), 'expected lab binary')
    for db, tables in ((LOG, set()), (SHARD, expected(slots))):
        with pymssql.connect('127.0.0.1', user, secret, port='15433', database=db,
                             timeout=30, login_timeout=8, autocommit=True) as c:
            preflight(c, db, tables)
        print('Preflight:', 'SHARD' if db == SHARD else 'LOG', len(tables), 'SELECT tables')
    # Keep ODBC diagnostics private. Never forward arbitrary stdout or stderr from a DB process.
    result = subprocess.run([str(exe.resolve()), '--lab'], input=f'{user}\n{secret}\n'.encode('ascii'),
                            cwd='/tmp', capture_output=True, timeout=180)
    lines = ['ItemWire: connected to private test copies', 'ItemWire: native RegisterRefTables PASS',
             *(f'ItemWire: ref={n} PASS' for n in (4, 11, 61, 62)), 'ItemWire: lab PASS']
    require(result.returncode == 0 and not result.stderr and result.stdout.splitlines() ==
            [s.encode('ascii') for s in lines], 'unexpected native output')
    print(*lines, sep='\n')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('executable', type=Path)
    parser.add_argument('slots', type=Path)
    args = parser.parse_args()
    if not os.isatty(0):
        parser.error('a private terminal is required for the interactive runner')
    try:
        with warnings.catch_warnings():
            warnings.simplefilter('error', getpass.GetPassWarning)
            run(args.executable, args.slots, getpass.getpass('Disposable reader: '), getpass.getpass('Lab secret: '))
    except Exception:
        sys.exit('ItemWire laboratory preflight or probe failed; do not publish driver diagnostics.')
