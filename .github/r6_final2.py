import pathlib, subprocess, sys

ROOT = pathlib.Path('.')

def sh(cmd):
    p = subprocess.run(cmd, capture_output=True, text=True, cwd=str(ROOT))
    return p.returncode, p.stdout, p.stderr

sh(['git', 'config', 'user.name', 'github-actions'])
sh(['git', 'config', 'user.email', 'actions@github.com'])

def stop(diag):
    pathlib.Path('r6-fail-diag.txt').write_text('\n'.join(diag) + '\n', encoding='utf-8')
    sys.exit(0)

rg = 'projects/hidden-gems-beta/src/server/RusticShapes.luau'
ok = False
diag = []
for ref in ['ac5a826', 'd1ed3c35']:
    rc, out, err = sh(['git', 'checkout', ref, '--', rg])
    diag.append('checkout %s: rc=%d out=%s err=%s' % (ref, rc, out.strip(), err.strip()))
    if rc == 0:
        ok = True
        break
if not ok:
    stop(diag)

cli = ROOT / '.github/r6_close.py'
s = cli.read_text(encoding='utf-8')
a = s.index('    def fnv(b):')
b = s.index('\n    ts = utc()', a)
newblock = ("    src_dir = ROOT / '.r6src'\n"
            "    rgpath = ROOT / 'projects/hidden-gems-beta/src/server/RusticShapes.luau'\n"
            "    if not rgpath.exists():\n"
            "        fail('restored source missing')\n"
            "    rg = rgpath.read_text(encoding='utf-8')\n")
s = s[:a] + newblock + s[b:]
oldlist = "['.github/r6_probe.py', '.github/workflows/r6-probe.yml', 'r6-probe-out.txt', '.github/r6_close.py', '.github/workflows/r6-close.yml']"
newlist = "['.github/r6_probe.py', '.github/workflows/r6-probe.yml', 'r6-probe-out.txt', '.github/r6_close.py', '.github/workflows/r6-close.yml', '.github/r6_norm.py', '.github/workflows/r6-norm.yml', '.github/r6_diag.py', '.github/workflows/r6-diag.yml', 'r6-diag.txt', '.github/r6_diag2.py', '.github/workflows/r6-diag2.yml', 'r6-diag2.txt', '.github/r6_repair.py', '.github/workflows/r6-repair.yml', 'r6-repair-diag.txt', '.github/r6_final.py', '.github/workflows/r6-final.yml', '.github/r6_final2.py', '.github/workflows/r6-final2.yml', 'r6-final-diag.txt', 'r6-fail-diag.txt']"
if oldlist not in s:
    diag.append('MISS cleanup list')
    stop(diag)
s = s.replace(oldlist, newlist, 1)
oldfail = "def fail(msg, extra=''):\n    STATUS.write_text('FAIL: ' + msg + '\\n' + extra, encoding='utf-8')\n    subprocess.run(['git', 'reset', '--hard', 'HEAD'], check=False)\n    raise SystemExit(0)"
newfail = "def fail(msg, extra=''):\n    STATUS.write_text('FAIL: ' + msg + '\\n' + extra, encoding='utf-8')\n    try:\n        open('r6-fail-diag.txt', 'a', encoding='utf-8').write('FAIL: ' + msg + '\\n' + extra + '\\n')\n    except Exception:\n        pass\n    subprocess.run(['git', 'reset', '--hard', 'HEAD'], check=False)\n    raise SystemExit(0)"
if oldfail not in s:
    diag.append('MISS fail block')
    stop(diag)
s = s.replace(oldfail, newfail, 1)
oldexcept = "except Exception as e:\n    try:\n        status = 'FAIL exception: ' + repr(e) + '\\n' + traceback.format_exc()\n        STATUS.write_text(status, encoding='utf-8')\n        subprocess.run(['git', 'reset', '--hard', 'HEAD'], check=False)\n    except Exception:\n        pass"
newexcept = "except Exception as e:\n    try:\n        status = 'FAIL exception: ' + repr(e) + '\\n' + traceback.format_exc()\n        STATUS.write_text(status, encoding='utf-8')\n        try:\n            open('r6-fail-diag.txt', 'a', encoding='utf-8').write(status + '\\n')\n        except Exception:\n            pass\n        subprocess.run(['git', 'reset', '--hard', 'HEAD'], check=False)\n    except Exception:\n        pass"
if oldexcept not in s:
    diag.append('MISS except block')
    stop(diag)
s = s.replace(oldexcept, newexcept, 1)
oldadd = "    subprocess.run(['git', 'add', '-A'], check=True)"
newadd = "    subprocess.run(['git', 'add', '-A'], check=True)\n    if (ROOT / 'captures/map-audit-r6-close/round-06').exists():\n        subprocess.run(['git', 'add', '-f', 'captures/map-audit-r6-close/round-06'], check=True)"
if oldadd not in s:
    diag.append('MISS add block')
    stop(diag)
s = s.replace(oldadd, newadd, 1)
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
if missing:
    diag.append('MISSING:\n' + '\n'.join(missing))
    stop(diag)
cli.write_text(s, encoding='utf-8')
p = subprocess.run([sys.executable, '.github/r6_close.py'])
sys.exit(p.returncode)
