import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
lock_path = ROOT / "SAVE-LOCK.md"
lock = lock_path.read_text(encoding="utf-8")
lock = lock.replace("RELEASED BY: PARTNER (Buffy)\n", "RELEASED BY:\n", 1)
lock = lock.replace("SINCE: 2026-12-17 01:17 UTC\n", "SINCE: 2026-12-17 01:39 UTC\n", 1)
entry = """## Lock from PARTNER (Buffy), 2026-12-17 01:39 UTC
Lock taken for map audit round 12 on BETA place 102583151469622: end-to-end gameplay pass in Play (mining seam pays Shards and fragments, Gemkin drops and copies, Deep Well open and pull, shop purchase and Stone Pickaxe price row "250 Shards + 20 Glimmer", travel doors, party and ultimate flows boot clean); ensure the two round 11 code fixes are in repo source so a restore keeps them; continue audit for critical, gameplay, navigation, visual and performance faults; save once through the gate, release the lock, push proof to origin and post round 12 on BOARD-BOOFY. Not publishing.

"""
marker = "## Release from PARTNER (Buffy), 2026-12-17 01:34 UTC"
if marker not in lock:
    raise SystemExit("round 11 release marker not found")
lock = lock.replace(marker, entry + marker, 1)
lock_path.write_text(lock, encoding="utf-8")
subprocess.run(["git", "add", "SAVE-LOCK.md"], check=True)
subprocess.run(["git", "rm", "-q", ".github/r12lock.py", ".github/workflows/tmp-r12lock.yml"], check=True)
subprocess.run(["git", "commit", "-m", "Round 12 lock: take BETA save lock"], check=True)
for attempt in range(5):
    r = subprocess.run(["git", "push", "origin", "HEAD:main"])
    if r.returncode == 0:
        break
    subprocess.run(["git", "fetch", "origin", "main"], check=True)
    subprocess.run(["git", "rebase", "origin/main"], check=True)
else:
    raise SystemExit("push failed")
