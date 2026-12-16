import base64, pathlib, subprocess, sys

def fnv(b):
    h = 2166136261
    for x in b:
        h ^= x
        h = (h * 16777619) & 0xffffffff
    return h

exps = [(2500, 3353389464), (2500, 240315782), (2500, 1407275712), (2500, 1495980288), (2500, 2219505024), (2500, 4057242384), (2500, 3344429744), (2500, 158667400), (1536, 391374504)]
raw = pathlib.Path('.r6src/01.b64').read_bytes()
clean = b''.join(raw.split())
diag = ['clean_len=%d clean_fnv=%d' % (len(clean), fnv(clean))]
found = []
pos = 0
for i, (ln, f) in enumerate(exps):
    lo = max(0, pos - 400)
    hi = min(len(clean) - ln, pos + 500)
    hit = None
    cands = []
    for p in range(lo, hi + 1):
        if fnv(clean[p:p + ln]) == f:
            hit = p
            break
    if hit is None:
        diag.append('MISS chunk %d expected_pos=%d range=%d..%d' % (i + 1, pos, lo, hi))
        break
    diag.append('HIT chunk %d pos=%d len=%d skip_before=%d' % (i + 1, hit, ln, hit - pos))
    found.append(clean[hit:hit + ln])
    pos = hit + ln

repaired = b''.join(found)
diag.append('found=%d assembled_len=%d assembled_fnv=%d' % (len(found), len(repaired), fnv(repaired)))
ok = len(found) == 9 and len(repaired) == 21536 and fnv(repaired) == 2565702880
if ok:
    try:
        src = base64.b64decode(repaired, validate=True)
        diag.append('src_len=%d src_fnv=%d' % (len(src), fnv(src)))
        ok = len(src) == 16151
    except Exception as e:
        diag.append('decode_err=' + repr(e))
        ok = False
pathlib.Path('r6-repair-diag.txt').write_text('\n'.join(diag) + '\n', encoding='utf-8')
if not ok:
    sys.exit(1)

pathlib.Path('.r6src/01.b64').write_bytes(repaired)
cli = pathlib.Path('.github/r6_close.py')
s = cli.read_text(encoding='utf-8')
a = s.index('    exp = [')
b = s.index("    b64 = b''.join")
new = ("    src_dir = ROOT / '.r6src'\n"
       "    files = sorted(src_dir.glob('*.b64')) if src_dir.exists() else []\n"
       "    if len(files) != 1:\n"
       "        fail('chunk count', repr([p.name for p in files]))\n"
       "    raw = files[0].read_bytes()\n"
       "    clean = b''.join(raw.split())\n"
       "    files[0].write_bytes(clean)\n")
s = s[:a] + new + s[b:]
old = "['.github/r6_probe.py', '.github/workflows/r6-probe.yml', 'r6-probe-out.txt', '.github/r6_close.py', '.github/workflows/r6-close.yml']"
newlist = "['.github/r6_probe.py', '.github/workflows/r6-probe.yml', 'r6-probe-out.txt', '.github/r6_close.py', '.github/workflows/r6-close.yml', '.github/r6_norm.py', '.github/workflows/r6-norm.yml', '.github/r6_diag.py', '.github/workflows/r6-diag.yml', 'r6-diag.txt', '.github/r6_diag2.py', '.github/workflows/r6-diag2.yml', 'r6-diag2.txt', '.github/r6_repair.py', '.github/workflows/r6-repair.yml', 'r6-repair-diag.txt']"
if old in s:
    s = s.replace(old, newlist, 1)
else:
    pathlib.Path('r6-repair-diag.txt').write_text('\n'.join(diag) + '\ncleanup_list_anchor_missing\n', encoding='utf-8')
    sys.exit(1)
cli.write_text(s, encoding='utf-8')
p = subprocess.run([sys.executable, '.github/r6_close.py'])
sys.exit(p.returncode)
