"""Conservative lexical SQL leads, not a binder. Never print SQL or literals."""
import re

# Preserve offsets and newlines so evidence is addressable in sys.sql_modules.
NOISE = re.compile(r"--[^\r\n]*|/\*.*?(?:\*/|\Z)|N?'(?:''|[^'])*(?:'|\Z)", re.S | re.I)
IDENT = r'(?:\[[^\]\r\n]+\]|[A-Za-z_][\w$#]*)'
USES = re.compile(
    r'\b(?P<verb>from|join|update|delete(?:\s+from)?|insert(?:\s+into)?|merge(?:\s+into)?|'
    r'truncate\s+table|exec(?:ute)?(?:\s+@\w+\s*=)?|call)\s+'
    r'(?P<path>(?:' + IDENT + r'\s*\.\s*(?:\.\s*)?){0,3}' + IDENT + r')', re.I)
FLAGS = {
    'begin_tran': r'\bbegin\s+(?:distributed\s+)?tran(?:saction)?\b', 'commit': r'\bcommit\b',
    'rollback': r'\brollback\b', 'save_tran': r'\bsave\s+tran(?:saction)?\b',
    'xact_abort': r'\bxact_abort\s+on\b', 'xact_state': r'\bxact_state\b',
    'try_catch': r'\bbegin\s+(?:try|catch)\b', 'legacy_error': r'@@error\b',
    'raise': r'\b(?:raiserror|throw)\b', 'return': r'\breturn\b', 'rowcount': r'@@rowcount\b',
    'nocount': r'\bset\s+nocount\s+on\b', 'dirty_read': r'\b(?:nolock|read\s+uncommitted)\b',
    'update_lock': r'\b(?:updlock|holdlock)\b',
    'dynamic': r'\b(?:sp_executesql\b|exec(?:ute)?\s*(?:\(|@\w+\s*(?!=)\b(?!\s*=)))',
}


def stripped(text):
    return NOISE.sub(lambda m: re.sub(r'[^\n]', ' ', m[0]), text)


def operation(verb):
    first = verb.split()[0].upper()
    return {'FROM': 'READ', 'JOIN': 'READ', 'EXEC': 'EXECUTE', 'CALL': 'EXECUTE',
            'TRUNCATE': 'DELETE'}.get(first, first)


def references(clean):
    for m in USES.finditer(clean):
        path = [t.strip().strip('[]') for t in re.split(r'\s*\.\s*', m['path'])]
        yield m.start('path'), operation(m['verb']), path


def inspect_module(text, names):
    clean = stripped(text)
    flags = [k for k, pat in FLAGS.items() if re.search(pat, clean, re.I)]
    leads = []
    for pos, op, path in references(clean):
        # Restrict names to catalog identifiers; no arbitrary identifiers or literals.
        name = names.get(path[-1].casefold())
        if name:
            leads.append(dict(line=1 + clean.count('\n', 0, pos), operation=op,
                              identifier=name, qualification=len(path), evidence='TOKEN_ONLY'))
    if 'dynamic' in flags:
        for m in NOISE.finditer(text):
            if m[0].startswith(('--', '/*')):
                continue
            for _, op, path in references(m[0]):
                name = names.get(path[-1].casefold())
                if name:
                    leads.append(dict(line=1 + text.count('\n', 0, m.start()), operation=op,
                                      identifier=name, qualification=len(path), evidence='DYNAMIC_LITERAL_LEAD'))
    return flags, leads


def parameter_default(text, parameter):
    # sys.parameters.has_default_value is not reliable for T-SQL. Preserve
    # only the presence and a limited non-sensitive default classification.
    if not parameter:
        return 'RETURN_TYPE'
    head = re.split(r'\b(?:AS\s+(?:BEGIN|SELECT|WITH|SET|DECLARE|IF|INSERT|UPDATE|DELETE)|RETURNS)\b',
                    stripped(text), maxsplit=1, flags=re.I)[0]
    match = re.search(re.escape(parameter) + r'\b\s+(?:as\s+)?(?:\[?\w+\]?\.)?\[?\w+\]?'
                      r'(?:\s*\([\w\s,]+\))?\s*(=)?', head, re.I)
    if not match:
        return 'REVIEW'
    if not match[1]:
        return 'NO_DEFAULT_SEEN'
    rest = text[match.end():].lstrip()
    if re.match(r'NULL\b', rest, re.I):
        return 'NULL_LITERAL'
    if re.match(r'(?:-1|0|1)(?:[,);\s]|$)', rest):
        return re.split('[,);\\s]', rest, 1)[0]
    return 'PRESENT_PRIVATE'
