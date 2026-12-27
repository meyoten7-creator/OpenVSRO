"""Offline C++ evidence index. Neither a compiler nor a protocol or SQL parser."""
from bisect import bisect_right
from pathlib import Path
import re
import subprocess

# Erase comments and strings without moving line numbers. Adjacent literal
# operands in e.g. AsyncQuery_CharDataLoader.cpp cross C++ source lines.
TOKENS = re.compile(r'''//[^\n]*|/\*.*?(?:\*/|\Z)|'(?:[^'\\\n]|\\.)*'|(?:u8|[uUL])?"(?:[^"\\\n]|\\.)*"''', re.S)
FUNCTION = re.compile(r'^(?:(?:[\w:*&<>]+)[ \t]+){0,7}([\w:~]+)\s*\([^;{}]*?\)\s*'
                      r'(?:const\s*)?(?:noexcept\s*)?(?::[^;{}]*)?\{', re.M)


def sources(root):
    paths = subprocess.check_output(['git', '-C', root, 'ls-files', '-z']).decode().split('\0')
    for path in paths:
        if path.startswith('ThirdParty/') or Path(path).suffix.lower() not in ('.h', '.cpp', '.c', '.hpp', '.inl'):
            continue
        yield Source(path, (root / path).read_text(encoding='utf-8-sig', errors='replace'))


class Source:
    def __init__(self, path, text):
        self.path, self.text = path, text
        parts = path.split('/')
        self.project = parts[2] if parts[0] == 'SilkroadOnline' else (parts[1] if parts[0]=='JMX_CommonServers' else parts[0])
        self.lines = [m.end() for m in re.finditer('\n', text)]
        self.strings = []
        code, stop = [], 0
        for m in TOKENS.finditer(text):
            code.append(text[stop:m.start()])
            token = m[0]
            code.append(re.sub('[^\n]', ' ', token))
            if token.endswith('"') and not token.startswith(('/', "'")):
                string = token[token.index('"')+1:-1]
                if self.strings and not text[self.strings[-1][1]:m.start()].strip():
                    pos, _, prev = self.strings.pop()
                    self.strings.append((pos, m.end(), prev + string))
                else:
                    self.strings.append((m.start(), m.end(), string))
            stop = m.end()
        self.code = ''.join(code) + text[stop:]
        self.starts, self.functions = [], []
        for m in FUNCTION.finditer(self.code):
            if m[1] in ('switch', 'if', 'for', 'while', 'catch'):
                continue
            self.starts.append(m.start())
            self.functions.append(m[1])

    def location(self, pos):
        idx = bisect_right(self.starts, pos) - 1
        return dict(project=self.project, path=self.path, line=bisect_right(self.lines, pos)+1,
                    preceding_symbol=self.functions[idx] if idx>=0 else 'FILE_SCOPE')
