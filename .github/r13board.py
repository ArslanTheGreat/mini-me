import subprocess, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
board = ROOT / "BOARD-BOOFY.md"
ENTRY_URL = "https://dpaste.com/5EV2JW5HG.txt"
ENTRY_TEXT = ENTRY_URL
MARK = "Hollow Lanterns map audit round 13 of 20 is DONE"


def fetch_entry():
    return urllib.request.urlopen(ENTRY_TEXT, timeout=30).read().decode("utf-8")


def prepend():
    entry = fetch_entry()
    text = board.read_text(encoding="utf-8-sig")
    if MARK in text[:6000]:
        raise SystemExit("round 13 entry already present")
    board.write_text(entry.rstrip("\n") + "\n\n" + text, encoding="utf-8-sig")
    subprocess.run(["git", "add", "BOARD-BOOFY.md"], check=True)
    subprocess.run(["git", "rm", "-q", ".github/r13board.py", ".github/workflows/tmp-hl-r13-board.yml"], check=True)
    subprocess.run(["git", "commit", "-m", "Map audit round 13: in-zone lighting, Outfitters prompt clearance, ore/fill glow; remove board helper"], check=True)


prepend()
for attempt in range(6):
    r = subprocess.run(["git", "push", "origin", "HEAD:main"])
    if r.returncode == 0:
        break
    subprocess.run(["git", "fetch", "origin", "main"], check=True)
    r2 = subprocess.run(["git", "rebase", "origin/main"])
    if r2.returncode != 0:
        subprocess.run(["git", "rebase", "--abort"])
        subprocess.run(["git", "reset", "--hard", "origin/main"], check=True)
        prepend()
else:
    raise SystemExit("push failed")
print("R13BOARD_OK")
