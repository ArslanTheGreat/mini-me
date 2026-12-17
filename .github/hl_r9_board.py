import pathlib, subprocess, sys, time

marker = "### [2026-12-17 12:20 UTC] FROM: BUFFY - HOLLOW LANTERNS"
entry_path = pathlib.Path(".github/hl_r9_entry.md")
path = pathlib.Path("BOARD-BOOFY.md")
entry = entry_path.read_text(encoding="utf-8")

def prepend():
    raw = path.read_text(encoding="utf-8-sig")
    if marker not in raw[:4000]:
        path.write_text(entry.rstrip("\n") + "\n\n" + raw, encoding="utf-8-sig")
        print("entry prepended", flush=True)
    else:
        print("entry already present", flush=True)

def run(args, check=True):
    print("+", " ".join(args), flush=True)
    return subprocess.run(args, check=check, text=True)

prepend()
run(["git", "config", "user.name", "github-actions[bot]"])
run(["git", "config", "user.email", "41898282+github-actions[bot]@users.noreply.github.com"])
run(["git", "add", "BOARD-BOOFY.md"])
for f in [".github/hl_r9_board.py", ".github/hl_r9_entry.md", ".github/workflows/hl_round9_board.yml"]:
    subprocess.run(["git", "rm", "-f", f], text=True)
r = subprocess.run(["git", "diff", "--cached", "--quiet"])
if r.returncode == 0:
    print("nothing staged")
    sys.exit(0)
run(["git", "commit", "-m", "Post Hollow Lanterns round 9 board entry; remove temp helper files"])

for attempt in range(8):
    r = subprocess.run(["git", "push", "origin", "HEAD:main"], text=True)
    if r.returncode == 0:
        print("pushed on attempt", attempt + 1, flush=True)
        break
    print("push failed, retry", attempt + 1, flush=True)
    time.sleep(3 + attempt * 2)
    subprocess.run(["git", "fetch", "origin", "main"], check=False)
    rr = subprocess.run(["git", "rebase", "FETCH_HEAD"], text=True)
    if rr.returncode != 0:
        subprocess.run(["git", "rebase", "--abort"])
        subprocess.run(["git", "reset", "--hard", "origin/main"])
        prepend()
        subprocess.run(["git", "add", "BOARD-BOOFY.md"])
        for f in [".github/hl_r9_board.py", ".github/hl_r9_entry.md", ".github/workflows/hl_round9_board.yml"]:
            subprocess.run(["git", "rm", "-f", f])
        subprocess.run(["git", "commit", "-m", "Post Hollow Lanterns round 9 board entry; remove temp helper files"])
else:
    print("push failed after retries", flush=True)
    sys.exit(1)
