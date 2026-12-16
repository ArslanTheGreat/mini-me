import pathlib, base64

def fnv(b):
    h = 2166136261
    for x in b:
        h ^= x
        h = (h * 16777619) & 0xffffffff
    return h

raw = pathlib.Path('.r6src/01.b64').read_bytes()
clean = b''.join(raw.split())
alpha = set(b'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/=')
bad = [i for i, c in enumerate(clean) if c not in alpha]
out = ['raw=%d clean=%d clean_fnv=%d bad_count=%d' % (len(raw), len(clean), fnv(clean), len(bad))]
if bad:
    spans = []
    s = bad[0]
    p = bad[0]
    for i in bad[1:]:
        if i > p + 1:
            spans.append((s, p))
            s = i
        p = i
    spans.append((s, p))
    for s, e in spans[:30]:
        out.append('span %d-%d len=%d ctx=%r' % (s, e, e - s + 1, clean[max(0, s - 40):e + 41]))
out.append('head=%r' % clean[:60])
out.append('tail=%r' % clean[-80:])
pathlib.Path('r6-diag2.txt').write_text('\n'.join(out) + '\n', encoding='utf-8')
