"""Read-only Phase 0 discovery. Python 3.11+, no server or external packages.

From the checkout: python tools/phase0/inventory.py . <new-output-dir>
Add --adjacent <project-folder> as needed. --stage <new-private-dir> writes
verified *copies* of backup media only; never give that directory to Git.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import stat
import subprocess
import tempfile
import zipfile
import zlib


BACKUP = {'.bak', '.trn'}
SQL = BACKUP | {'.sql', '.bacpac', '.dacpac', '.mdf', '.ndf', '.ldf', '.bkp', '.dif', '.diff'}
ARCHIVE = {'.zip', '.rar', '.7z', '.tgz', '.tar', '.gz', '.cab'}
MEDIA = {'.pk2', '.nvm', '.nvo', '.map', '.sit', '.srt', '.efx', '.mp3', '.ttf', '.fon', '.ddj', '.bsr', '.bsk', '.ban', '.bms', '.bmt', '.efp',
         '.ifo', '.mfo', '.2dt', '.cpd', '.m', '.t', '.bof', '.lua', '.res', '.ico', '.rc', '.wav', '.bmp',
         '.tlb', '.manifest', '.dds', '.png', '.tga', '.dat', '.ogg', '.jpg'}
CODE = {'.cpp', '.h', '.hpp', '.c', '.inl', '.ipp', '.vcxproj', '.filters', '.md'}
GIB = 1 << 30


def read_digest(stream, limit, output=None):
    digest, n, head = hashlib.sha256(), 0, b''
    while data := stream.read(1024 * 1024):
        n += len(data)
        if n > limit:
            raise ValueError('read limit exceeded')
        if len(head) < 16:
            head += data[:16 - len(head)]
        digest.update(data)
        if output is not None:
            output.write(data)
    return digest.hexdigest(), n, head


def signature(head):
    for sig, name in [(b'TAPE', 'TAPE signature only'), (b'PK\x03\x04', 'ZIP'),
                      (b'JoyMax File', 'JoyMax file prefix'), (b'JMXV', 'JMXV'),
                      (b'\0\0\0\0\x20\0\0\0\xff\xff\0\0', 'Win32 resource header'),
                      (b'\0\0\x01\0', 'ICO header'), (b'BM', 'BMP prefix'), (b'RIFF', 'RIFF')]:
        if head.startswith(sig):
            return name
    return 'unknown / text; not parsed'


def kind(name):
    ext = Path(name).suffix.lower()
    if ext in BACKUP:
        return 'backup'
    if ext in SQL:
        return 'database artifact'
    if ext in ARCHIVE:
        return 'container'
    if ext == '.pk2':
        return 'PK2'
    if ext=='.txt' and any(x in '/' + name.lower() for x in ('/textdata/', '/resinfo/', '/res_ui/',
            '/navmesh/', '/dungeon/', '/data/', '/regioninfo.txt')):
        return 'loose resource candidate'
    if ext in MEDIA or (('/client/' in '/' + name.lower() or '/res/' in '/' + name.lower())
                        and ext not in CODE):
        return 'loose resource candidate'
    return None


def media_copy(open_source, expected, size, stage):
    # Never use a ZIP member path or SQL metadata to name an output file.
    leaf = expected[:16] + '.bak'
    dest = stage / leaf
    if dest.is_symlink():
        raise ValueError('link at output')
    if not dest.exists():
        with tempfile.NamedTemporaryFile(dir=stage, delete=False) as tmp:
            path = Path(tmp.name)
            try:
                with open_source() as stream:
                    actual, n, _ = read_digest(stream, size, tmp)
                if (actual, n) != (expected, size):
                    raise ValueError('changed during staging')
                tmp.flush()
                os.fsync(tmp.fileno())
                tmp.close()
                path.chmod(0o400)
                os.link(path, dest)  # exclusive publish, no overwriting
            finally:
                tmp.close()
                path.unlink(missing_ok=True)
    with dest.open('rb') as f:
        if read_digest(f, size)[:2] != (expected, size):
            raise ValueError('staging digest mismatch')
    return leaf


def record(open_source, path, size, category, stage, **extra):
    with open_source() as f:
        sha, n, head = read_digest(f, size)
    if size != n:
        raise ValueError('file size mismatch')
    item = dict(path=path, category=category, bytes=n, sha256=sha, signature=signature(head), **extra)
    if category == 'backup':
        item['media'] = sha[:16] + '.bak'
        if stage is not None:
            media_copy(open_source, sha, n, stage)
    return item


def zip_entries(path, label, stage, budget=8 * GIB):
    """Read each identified member by index, not ambiguous names. No extractall."""
    rows, issues, seen = [], [], set()
    with zipfile.ZipFile(path) as z:
        for idx, m in enumerate(z.infolist()):
            if m.is_dir():
                continue
            name = m.filename.replace('\\', '/')
            full = f'{label}!/{name}'
            parts = name.split('/')
            key = name.casefold()
            bad = (not name or any(t in ('', '.', '..') or ':' in t or t.endswith((' ', '.')) for t in parts)
                   or any(ord(x) < 32 for x in name) or key in seen or stat.S_ISLNK(m.external_attr >> 16))
            seen.add(key)
            if bad:
                issues.append({'path': label, 'index': idx, 'reason': 'unsafe or duplicate normalized member'})
                continue
            category = kind(name)
            if not category:
                continue
            if (m.flag_bits & 1) or m.file_size > budget or category == 'container':
                issues.append({'path': full, 'index': idx, 'reason': 'encrypted, over budget or nested; inspect separately'})
                continue
            budget -= m.file_size
            try:
                item = record(lambda: z.open(m), full, m.file_size, category, stage,
                              member_index=idx, compressed_bytes=m.compress_size,
                              crc32=f'{m.CRC:08x}', crc_check='PASS')
                rows.append(item)
            except (ValueError, OSError, zipfile.BadZipFile, zlib.error, NotImplementedError) as exc:
                issues.append({'path': full, 'index': idx, 'reason': type(exc).__name__})
    return rows, issues


def discover(roots, stage=None):
    records, issues, paths = [], [], {}
    for label, root in roots:
        if not root.is_dir():
            raise NotADirectoryError(root)
        if label in paths:
            raise ValueError('use distinct root names')
        paths[label] = str(root)
        def problem(e):
            issues.append({'path': str(e.filename), 'reason': type(e).__name__})
        for folder, dirs, files in os.walk(root, onerror=problem):
            base = Path(folder)
            for d in sorted(dirs[:]):
                if d == '.git':
                    dirs.remove(d)
                elif (base / d).is_symlink():
                    issues.append({'path': f'{label}/{(base / d).relative_to(root)}', 'reason': 'directory link not followed'})
                    dirs.remove(d)
            dirs.sort()
            for f in sorted(files):
                p = base / f
                name = f'{label}/{p.relative_to(root).as_posix()}'
                category = kind(name)
                if not category:
                    continue
                if p.is_symlink() or not p.is_file():
                    issues.append({'path': name, 'reason': 'non-regular input'})
                    continue
                try:
                    records.append(record(lambda: p.open('rb'), name, p.stat().st_size, category, stage))
                    if category == 'container':
                        if p.suffix.lower() == '.zip':
                            members, problems = zip_entries(p, name, stage)
                            records.extend(members)
                            issues.extend(problems)
                        else:
                            issues.append({'path': name, 'reason': 'non-ZIP; not unpacked'})
                except (OSError, ValueError, zipfile.BadZipFile) as exc:
                    issues.append({'path': name, 'reason': type(exc).__name__})
    return dict(roots=paths, excluded=['.git'], files=records, coverage_issues=issues)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('checkout', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('--adjacent', action='append', type=Path, default=[])
    parser.add_argument('--stage', type=Path)
    args = parser.parse_args()
    root = args.checkout.resolve(strict=True)
    roots = [('repo', root)] + [(p.name, p.resolve(strict=True)) for p in args.adjacent]
    output = args.output.resolve()
    if any(output.is_relative_to(p) for _, p in roots):
        parser.error('output must be outside the source roots')
    if args.stage:
        stage = args.stage.resolve()
        if stage.is_relative_to(output) or output.is_relative_to(stage):
            parser.error('keep the private media tree separate from the output tree')
        if any(stage.is_relative_to(p) for _, p in roots):
            parser.error('staging must be outside the source roots')
        stage.mkdir(mode=0o700, parents=True, exist_ok=False)
    report = discover(roots, args.stage)
    report['checkout'] = subprocess.check_output(['git', '-C', root, 'rev-parse', 'HEAD'], text=True).strip()
    args.output.mkdir(parents=True, exist_ok=False)
    with (args.output / 'inputs.json').open('x', encoding='utf-8') as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
        f.write('\n')
    print(len(report['files']), 'inputs;', len(report['coverage_issues']), 'coverage issues')
    if report['coverage_issues']:
        raise SystemExit(2)


if __name__ == '__main__':
    main()
