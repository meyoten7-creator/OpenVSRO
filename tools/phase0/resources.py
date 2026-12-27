"""Index supplied loose resources and code paths. No archive unpacking or writes to game files.

The .res reader is for Win32 compiled resources, NOT Joymax's PK2 format.
Path literals are evidence of source references, never evidence of archive content.
"""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import struct

from cpp_index import sources
from sql_audit import json_file, require
from sql_extract import csv_file

EXT = 'pk2 txt bsr bsk ban bms bmt bof efx efp ddj dds png tga bmp ico wav ogg mp3 mfo ifo nvm nvo map dat 2dt sit cpd dat lua ttf fon raw bsg bsl div t'.split()
PATH = re.compile(r'[a-zA-Z0-9_ .%/\\*+#-]{0,250}\.(' + '|'.join(EXT) + ')', re.I)
TYPES = {1:'CURSOR', 2:'BITMAP', 3:'ICON', 4:'MENU', 5:'DIALOG', 6:'STRING', 7:'FONTDIR',
         8:'FONT', 9:'ACCELERATOR', 10:'RCDATA', 11:'MESSAGETABLE', 12:'GROUP_CURSOR',
         14:'GROUP_ICON', 16:'VERSION', 17:'DLGINCLUDE', 19:'PLUGPLAY', 20:'VXD', 21:'ANICURSOR',
         22:'ANIICON', 23:'HTML', 24:'MANIFEST'}


def align(n):
    return (n + 3) & ~3


def identifier(data, pos, end):
    require(pos+2 <= end, 'missing .res identifier')
    val, = struct.unpack_from('<H', data, pos)
    if val == 0xffff:
        require(pos+4 <= end, 'truncated .res ordinal')
        return struct.unpack_from('<H', data, pos+2)[0], pos+4
    i = pos
    while i+2 <= end:
        if not data[i:i+2].strip(b'\0'):
            # Named resources are not payload text. Report identifier form only.
            return 'NAMED' if i>pos else 'EMPTY', i+2
        i += 2
    raise ValueError('unclosed .res name')


def winres(data):
    start = 0
    while start < len(data):
        require(start + 8 <= len(data), 'truncated .res header')
        length, header = struct.unpack_from('<II', data, start)
        payload = start + header
        require(header>=24 and header%4==0 and payload+length<=len(data), 'invalid .res bounds')
        kind, p = identifier(data, start+8, payload)
        name, p = identifier(data, p, payload)
        p = align(p)
        require(p+16<=payload, 'no .res metadata')
        _, flags, lang, _, _ = struct.unpack_from('<IHHII', data, p)
        if not (start==0 and length==0 and kind==name==0):
            yield dict(offset=payload, payload_bytes=length, resource_type=TYPES.get(kind, str(kind)),
                       resource_id=name, language_id=f'0x{lang:04X}', flags=flags,
                       sha256=hashlib.sha256(data[payload:payload+length]).hexdigest())
        start = align(payload + length)


def identify(data, suffix):
    if suffix=='.res':
        rows = list(winres(data))
        return f'Win32 RES; {len(rows)} entries', rows
    if suffix=='.ico':
        reserved, kind, count = struct.unpack_from('<HHH', data)
        require(not reserved and kind==1 and count and len(data)>=6+count*16, 'invalid ICO directory')
        shapes = []
        for i in range(count):
            w, h, _, _, _, bpp, size, offset = struct.unpack_from('<BBBBHHII', data, 6+i*16)
            require(offset>=6+count*16 and offset+size<=len(data), 'invalid ICO entry')
            shapes.append(f'{w or 256}x{h or 256}/{bpp}bpp')
        return 'ICO ' + '|'.join(shapes), []
    if suffix=='.wav' and data[:4]==b'RIFF' and data[8:12]==b'WAVE':
        return 'RIFF WAVE header', []
    if suffix=='.bmp' and data[:2]==b'BM':
        return 'BMP header', []
    if suffix=='.rc':
        cp = re.search(br'code_page\((\d+)\)', data)
        return 'Win32 RC source; declared code page ' + (cp[1].decode() if cp else 'not detected'), []
    if suffix=='.manifest':
        return 'manifest by suffix', []
    return 'UNCLASSIFIED', []


def loose(root, inputs):
    files, records = [], []
    for x in inputs['files']:
        if x['category'] != 'loose resource candidate':
            continue
        path = x['path']
        info = dict(path=path, role='client source tree' if path.startswith('repo/SilkroadOnline/Client/')
                    else 'other; not client pack evidence')
        if path.startswith('repo/') and '!/' not in path:
            local = root / path[5:]
            require(local.resolve().is_relative_to(root.resolve()) and not local.is_symlink(), 'unsafe path')
            data = local.read_bytes()
            require(hashlib.sha256(data).hexdigest()==x['sha256'], 'repeat discovery: changed loose resource')
            info['detected'], rows = identify(data, local.suffix.lower())
            records.extend(dict(path=path, **r) for r in rows)
        else:
            info['detected'] = 'REVIEW_OUTSIDE_CHECKOUT'
        files.append(info)
    return files, records


def source_paths(root):
    paths, tables = [], []
    for src in sources(root):
        if not src.path.startswith(('SilkroadOnline/Client/', 'JMX_Library/NavMesh_new/',
                                    'SilkroadOnline/Server/', 'JMX_Library/gfx/')):
            continue
        for pos, end, string in src.strings:
            clean = string.replace('\\\\', '\\')
            if '.' not in clean:
                continue
            m = PATH.fullmatch(clean)
            if not m or clean.startswith(('\\\\', '//', '=', '+', '-', '@')):
                continue
            lead = dict(**src.location(pos), path_literal=clean, ext=m[1].lower(),
                        form='PATTERN' if '%' in clean or '*' in clean else 'LITERAL_OR_FRAGMENT')
            paths.append(lead)
            if src.path=='SilkroadOnline/Client/client/CGame.cpp':
                tail = re.match(r',\s*(\d+),\s*(TRUE|FALSE)\s*\}', src.text[end:end+54])
                if tail and 'textdata' in clean:
                    tables.append(dict(path=src.path, line=lead['line'], manager='Media.pk2',
                                       template=clean, selector=int(tail[1]), file_list=tail[2],
                                       verified_in_archive='NOT_TESTED'))
    return paths, tables


def run(root, manifest, out):
    inputs = json.loads(manifest.read_text(encoding='utf-8'))
    files, records = loose(root, inputs)
    paths, tables = source_paths(root)
    packs = [x for x in inputs['files'] if x['category']=='PK2' or x['signature']=='JoyMax file prefix']
    out.mkdir(parents=True, exist_ok=False)
    json_file(out/'archives.json', dict(checkout=inputs['checkout'], input_manifest='../inputs.json',
              discovered=packs, extraction='NOT_ATTEMPTED' if packs else 'BLOCKED_NO_ARCHIVE_INPUT',
              internal_files=[], changes=[], discovery_issues=inputs['coverage_issues']))
    csv_file(out/'loose.csv', files)
    csv_file(out/'win32-entries.csv', records)
    csv_file(out/'path-literals.csv', paths)
    csv_file(out/'media-tables.csv', tables)
    print(len(files), 'loose resources;', len(records), 'compiled entries;', len(paths), 'source literals;',
          len(tables), 'Media selectors')
    print(Counter(x['ext'] for x in paths))


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('root', type=Path)
    p.add_argument('inputs', type=Path)
    p.add_argument('out', type=Path)
    args = p.parse_args()
    run(args.root, args.inputs, args.out)
