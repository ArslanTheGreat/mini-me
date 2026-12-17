import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
lock_path = ROOT / "SAVE-LOCK.md"
lock = lock_path.read_text(encoding="utf-8")
lock = lock.replace("RELEASED BY: PARTNER (Buffy)\n", "RELEASED BY:\n", 1)
lock = lock.replace("SINCE: 2026-12-17 01:04 UTC\n", "SINCE: 2026-12-17 01:17 UTC\n", 1)
entry = """## Lock from PARTNER (Buffy), 2026-12-17 01:17 UTC
Lock taken for map audit round 11 on BETA place 102583151469622: fix remaining 2 Sunlit edge samples at z550 and 3 Waterfall cliff/ceiling samples at z3140 if real; check waterfall look in Play; fix FieldBag shop price row to "250 Shards + 20 Glimmer" and bind Save.leave to Players.PlayerRemoving; continue full audit for critical, gameplay, navigation, visual, polish and performance faults; save once through the gate, release the lock, push proof to origin and post round 11 on BOARD-BOOFY. Not publishing.

"""
marker = "## Release from PARTNER (Buffy), 2026-12-17 01:14 UTC"
if marker not in lock:
    raise SystemExit("round 10 release marker not found")
lock = lock.replace(marker, entry + marker, 1)
lock_path.write_text(lock, encoding="utf-8")
subprocess.run(["git", "add", "SAVE-LOCK.md"], check=True)
subprocess.run(["git", "rm", "-q", ".github/r11lock.py", ".github/workflows/tmp-r11lock.yml"], check=True)
subprocess.run(["git", "commit", "-m", "Round 11 lock: take BETA save lock"], check=True)
for attempt in range(5):
    r = subprocess.run(["git", "push", "origin", "HEAD:main"])
    if r.returncode == 0:
        break
    subprocess.run(["git", "fetch", "origin", "main"], check=True)
    subprocess.run(["git", "rebase", "origin/main"], check=True)
else:
    raise SystemExit("push failed")
