import subprocess
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
p = ROOT / "SAVE-LOCK.md"
s = p.read_text(encoding="utf-8")
old = """HOLDER: none
SINCE:
RELEASED BY: PARTNER (Buffy)
EXPIRES:
PUBLISHED: BETA saved v781, published as version 681 at 2026-12-15 19:01 UTC. The next publish carries v781."""
new = """HOLDER: PARTNER (Buffy)
SINCE: 2026-12-17 03:12 UTC
RELEASED BY:
EXPIRES:
PUBLISHED: BETA saved v781, published as version 681 at 2026-12-15 19:01 UTC. The next publish carries v781."""
if old not in s:
    raise SystemExit("lock header not found")
s = s.replace(old, new, 1)
section = """## Lock from PARTNER (Buffy), 2026-12-17 03:12 UTC
Lock taken for map audit round 13 on BETA place 102583151469622 only: stop the legacy root TravelDoors script from starting old doors in the Rift map or disable it cleanly and check in Play that old doors never appear; fix or remove the 3 non-fatal client WaitForChild warnings (DeepWellRemotes, GirlCardRemotes, GearRemotes); set pooled HG_HitPool.Chip CastShadow=false and confirm in Play; then continue the 20-round audit on BETA parts not checked in Play yet: Deep Well area, dark cave and vault paths, town buildings inside, signs and prompts, phone-size gameplay checks; fix what is wrong in the same round and prove in Play; save once with save_place at the end of the round, release the lock, post proof on origin and round 13 on BOARD-BOOFY. Do not edit or save Hollow Lanterns or Lost Meridian. Not publishing.

"""
marker = "## Release from PARTNER (Buffy), 2026-12-17 02:43 UTC"
if "## Lock from PARTNER (Buffy), 2026-12-17 03:12 UTC" not in s:
    if marker not in s:
        raise SystemExit("marker not found")
    s = s.replace(marker, section + marker, 1)
p.write_text(s, encoding="utf-8", newline="")
subprocess.run(["git", "add", "SAVE-LOCK.md"], cwd=ROOT, check=True)
subprocess.run(["git", "rm", "-q", ".github/r13lock.py", ".github/workflows/tmp-r13lock.yml"], cwd=ROOT, check=True)
subprocess.run(["git", "commit", "-m", "Round 13: take BETA save lock as PARTNER (Buffy)"], cwd=ROOT, check=True)
for _ in range(20):
    r = subprocess.run(["git", "push", "origin", "HEAD:main"], cwd=ROOT)
    if r.returncode == 0:
        break
    time.sleep(2)
    subprocess.run(["git", "fetch", "origin", "main"], cwd=ROOT, check=True)
    subprocess.run(["git", "rebase", "origin/main"], cwd=ROOT, check=True)
else:
    raise SystemExit("push failed")
