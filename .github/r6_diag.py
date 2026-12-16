import base64, pathlib

def fnv(b):
    h = 2166136261
    for x in b:
        h ^= x
        h = (h * 16777619) & 0xffffffff
    return h

out = []
raw = pathlib.Path('.r6src/01.b64').read_bytes()
clean = b''.join(raw.split())
out.append('raw=%d clean=%d clean_fnv=%d' % (len(raw), len(clean), fnv(clean)))
try:
    src = base64.b64decode(clean, validate=True)
    out.append('src=%d src_fnv=%d' % (len(src), fnv(src)))
    txt = src.decode('utf-8', errors='replace')
    out.append('lines=%d' % (txt.count('\n') + 1))
    for m in ['lowBase', 'crownAlreadyThere', 'HG_SpotId']:
        out.append('%s=%s' % (m, m in txt))
except Exception as e:
    out.append('decode_err=' + repr(e))

checks = [
    ('SAVE-LOCK.md', 'HOLDER: PARTNER (Buffy)\nSINCE: 2026-12-16 17:28 UTC\nRELEASED BY: PARTNER (Buffy)\nEXPIRES:'),
    ('SAVE-LOCK.md', 'PUBLISHED: BETA saved v718, published as version 681 at 2026-12-15 19:01 UTC. The next publish carries v718.\n\n\n'),
    ('BOARD-BOOFY.md', '# BOARD-BOOFY - our side only\n\n'),
    ('docs/MAP-AUDIT-R6-CLOSE.md', 'rounds 6 to 20 stay NOT STARTED.**'),
    ('docs/MAP-AUDIT-R6-CLOSE.md', 'rounds 6 to 20 NOT STARTED)'),
    ('docs/MAP-AUDIT-R6-CLOSE.md', '| 6 | NOT STARTED | Boofy + us | `captures/map-audit-r6-close/round-06/` | props, lights and signs |'),
    ('projects/hidden-gems/progress.json', '"features": [\n'),
]
for path, anchor in checks:
    t = pathlib.Path(path).read_text(encoding='utf-8')
    out.append('anchor %s: %s' % (path, anchor in t))
out.append('files: ' + ', '.join(sorted(p.name for p in pathlib.Path('.r6src').glob('*'))))
pathlib.Path('r6-diag.txt').write_text('\n'.join(out) + '\n', encoding='utf-8')
