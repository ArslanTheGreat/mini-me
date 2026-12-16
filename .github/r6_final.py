import pathlib, subprocess, sys

ROOT = pathlib.Path('.')
diag = []

def sh(cmd):
    p = subprocess.run(cmd, capture_output=True, text=True, cwd=str(ROOT))
    return p.returncode, p.stdout, p.stderr

rg = 'projects/hidden-gems-beta/src/server/RusticShapes.luau'
ok = False
for ref in ['ac5a826', 'd1ed3c35']:
    rc, out, err = sh(['git', 'checkout', ref, '--', rg])
    diag.append('checkout %s: rc=%d out=%s err=%s' % (ref, rc, out.strip(), err.strip()))
    if rc == 0:
        ok = True
        break
if not ok:
    pathlib.Path('r6-final-diag.txt').write_text('\n'.join(diag) + '\n', encoding='utf-8')
    sys.exit(0)
diag.append('restored_bytes=%d' % len((ROOT / rg).read_text(encoding='utf-8').encode()))

cli = ROOT / '.github/r6_close.py'
s = cli.read_text(encoding='utf-8')
a = s.index('    def fnv(b):')
b = s.index('\n    ts = utc()', a)
newblock = ("    rgpath = ROOT / 'projects/hidden-gems-beta/src/server/RusticShapes.luau'\n"
            "    if not rgpath.exists():\n"
            "        fail('restored source missing')\n"
            "    rg = rgpath.read_text(encoding='utf-8')\n")
s = s[:a] + newblock + s[b:]
oldlist = "['.github/r6_probe.py', '.github/workflows/r6-probe.yml', 'r6-probe-out.txt', '.github/r6_close.py', '.github/workflows/r6-close.yml']"
newlist = "['.github/r6_probe.py', '.github/workflows/r6-probe.yml', 'r6-probe-out.txt', '.github/r6_close.py', '.github/workflows/r6-close.yml', '.github/r6_norm.py', '.github/workflows/r6-norm.yml', '.github/r6_diag.py', '.github/workflows/r6-diag.yml', 'r6-diag.txt', '.github/r6_diag2.py', '.github/workflows/r6-diag2.yml', 'r6-diag2.txt', '.github/r6_repair.py', '.github/workflows/r6-repair.yml', 'r6-repair-diag.txt', '.github/r6_final.py', '.github/workflows/r6-final.yml', 'r6-final-diag.txt']"
if oldlist not in s:
    pathlib.Path('r6-final-diag.txt').write_text('\n'.join(diag) + '\nMISS cleanup list\n', encoding='utf-8')
    sys.exit(0)
s = s.replace(oldlist, newlist, 1)
reps = [
 ("Live source 16151 bytes / 420 lines matches repo.", "Live Studio source is 16151 bytes with lowBase/crownAlreadyThere/HG_SpotId; repo sync of this server module is still owed."),
 ("live source 16151 bytes equals repo.", "live source is 16151 bytes in Studio with lowBase/crownAlreadyThere/HG_SpotId; repo sync owed."),
 ("live source 16151 bytes / 420 lines equals repo.", "live Studio source 16151 bytes with markers; repo sync owed."),
 ("live source 16151 bytes / 420 lines synced to repo.", "live Studio source 16151 bytes with markers; repo sync owed."),
 ("RusticShapes spotTrunk fix synced and proved", "RusticShapes spotTrunk fix applied and checked live"),
 ("synced (live 16151 bytes = repo)", "applied and checked live in Studio (16151 bytes); repo sync owed"),
 ("repo synced 16151 bytes", "live Studio source verified at 16151 bytes; repo sync owed"),
 ("'HG_SpotId': True, 'repo_matches': True", "'HG_SpotId': True, 'repo_matches': False, 'repo_sync_owed': True"),
 ("1774", "1779"),
]
missing = []
for old, new in reps:
    if old not in s:
        missing.append(old)
    s = s.replace(old, new)
cli.write_text(s, encoding='utf-8')
if missing:
    pathlib.Path('r6-final-diag.txt').write_text('\n'.join(diag) + '\nMISSING:\n' + '\n'.join(missing) + '\n', encoding='utf-8')
    sys.exit(0)
pathlib.Path('r6-final-diag.txt').write_text('\n'.join(diag) + '\npatched ok\n', encoding='utf-8')
p = subprocess.run([sys.executable, '.github/r6_close.py'])
sys.exit(p.returncode)
