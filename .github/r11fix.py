import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

board_path = ROOT / "BOARD-BOOFY.md"
board = board_path.read_text(encoding="utf-8")
board = board.replace(
    "repo `projects/hidden-gems-beta/src/server/Save.luau` updated to match.",
    "repo `projects/hidden-gems-beta/src/server/Save.luau` already has `Save.bindLeave()` binding.",
)
board = board.replace(
    "repo `projects/hidden-gems-beta/src/server/Save.luau` updated.",
    "repo `projects/hidden-gems-beta/src/server/Save.luau` already has `Save.bindLeave()` binding.",
)
board_path.write_text(board, encoding="utf-8")

proof_dir = ROOT / "captures/map-audit-r6-close/round-11"
report_path = proof_dir / "report.md"
report = report_path.read_text(encoding="utf-8")
report = report.replace(
    "Repo `projects/hidden-gems-beta/src/server/Save.luau` updated to match.",
    "Repo `projects/hidden-gems-beta/src/server/Save.luau` already has `Save.bindLeave()` binding.",
)
report_path.write_text(report, encoding="utf-8")

evidence_path = proof_dir / "evidence.json"
evidence = json.loads(evidence_path.read_text(encoding="utf-8"))
evidence["fixes"]["save_leave"].pop("repo_updated", None)
evidence["fixes"]["save_leave"]["repo_binding"] = "projects/hidden-gems-beta/src/server/Save.luau already has Save.bindLeave()"
evidence_path.write_text(json.dumps(evidence, indent=2) + "\n", encoding="utf-8")

subprocess.run(["git", "add", "BOARD-BOOFY.md"], check=True)
subprocess.run(
    [
        "git",
        "add",
        "-f",
        "captures/map-audit-r6-close/round-11/report.md",
        "captures/map-audit-r6-close/round-11/evidence.json",
    ],
    check=True,
)
subprocess.run(["git", "rm", "-q", ".github/r11fix.py", ".github/workflows/tmp-r11fix.yml"], check=True)
subprocess.run(["git", "commit", "-m", "Round 11 proof wording: repo Save binding already present"], check=True)
for attempt in range(5):
    r = subprocess.run(["git", "push", "origin", "HEAD:main"])
    if r.returncode == 0:
        break
    subprocess.run(["git", "fetch", "origin", "main"], check=True)
    subprocess.run(["git", "rebase", "origin/main"], check=True)
else:
    raise SystemExit("push failed")
