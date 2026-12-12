"""Guard: every push that changes work also posts a board heading.

A commit on `origin/main` in the last 24 hours that touches `src/`, `plans/`, `docs/` or
`scripts/` must also touch `BOARD-BUFFY.md`. A commit that only changes the board is fine.
This reads `git log` only - no network, no fetch.

`RULE_START` is the minute the rule was written. Commits before it are history and cannot
be re-posted, so the check lists them under `--audit` and does not fail on them:

    python3 scripts/test/test_every_push_posts.py --audit
"""
from __future__ import annotations

import argparse
import subprocess
import sys
import unittest
from datetime import datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BOARD = "BOARD-BUFFY.md"
WORK = ("src/", "plans/", "docs/", "scripts/")
WINDOW = timedelta(hours=24)
RULE_START = datetime(2026, 12, 12, 22, 29)  # the commit before the rule landed
EPOCH = datetime(1970, 1, 1)
REF = "origin/main"


def log(ref: str = REF, limit: int = 400) -> list[dict]:
    """The last `limit` commits on `ref`: hash, epoch seconds, subject and files."""
    run = subprocess.run(["git", "log", ref, "-n", str(limit),
                          "--format=%x1e%H%x1f%ct%x1f%s", "--name-only"],
                         cwd=ROOT, capture_output=True, text=True)
    if run.returncode != 0:
        return []
    rows = []
    for chunk in run.stdout.split("\x1e"):
        chunk = chunk.strip("\n")
        if not chunk:
            continue
        head, _, rest = chunk.partition("\n")
        cells = head.split("\x1f")
        if len(cells) < 3:
            continue
        rows.append({"hash": cells[0], "epoch": int(cells[1]), "subject": cells[2],
                     "files": [line.strip() for line in rest.splitlines() if line.strip()]})
    return rows


def work_roots(files: list[str]) -> list[str]:
    """The work folders a commit touched, in the order of WORK."""
    hits = []
    for folder in WORK:
        if any(name == folder.rstrip("/") or name.startswith(folder) for name in files):
            hits.append(folder.rstrip("/"))
    return hits


def faults(rows: list[dict], start: datetime = RULE_START,
           now: datetime | None = None) -> list[str]:
    """One line per work commit in the window with no board heading, and none when clean."""
    now = now or datetime.now()
    found = []
    for row in rows:
        when = datetime.fromtimestamp(row["epoch"])
        if now - when > WINDOW or when < start:
            continue
        if BOARD in row["files"]:
            continue
        hits = work_roots(row["files"])
        if not hits:
            continue
        found.append("no-heading: %s %r touches %s and not %s - rule every-push-posts"
                     % (row["hash"][:7], row["subject"][:70], " ".join(hits), BOARD))
    return found


def audit(rows: list[dict], now: datetime | None = None) -> list[str]:
    """Every work commit in the window with no heading, including those before the rule."""
    return faults(rows, start=EPOCH, now=now)


def row(sha: str, subject: str, files: list[str], when: datetime | None = None) -> dict:
    """One commit, for the fixed-clock tests."""
    when = when or datetime(2026, 12, 12, 23, 0)
    return {"hash": sha, "epoch": int(when.timestamp()), "subject": subject, "files": files}


class EveryPushPosts(unittest.TestCase):
    def test_a_work_commit_with_no_heading_is_a_fault(self) -> None:
        found = faults([row("a" * 40, "Pass 139: the ore is graded", ["src/Config.luau"])])
        self.assertEqual(1, len(found), "a src change with no board heading must be a fault")
        self.assertIn("no-heading", found[0])
        self.assertIn("every-push-posts", found[0])

    def test_each_work_folder_counts(self) -> None:
        for path in ("plans/QUEUE-REPO.md", "docs/STANDING-RULES.md",
                     "scripts/post_heading.py", "src/shared/Config.luau"):
            found = faults([row("b" * 40, "work", [path])])
            self.assertEqual(1, len(found), "%s with no heading must be a fault" % path)

    def test_a_commit_that_works_and_posts_is_fine(self) -> None:
        found = faults([row("c" * 40, "work", ["docs/STANDING-RULES.md", BOARD])])
        self.assertEqual([], found, "a commit that posts a heading is compliant")

    def test_a_board_only_commit_is_fine(self) -> None:
        self.assertEqual([], faults([row("d" * 40, "board: the two clocks", [BOARD])]),
                         "a board-only push needs nothing else")
        self.assertEqual([], faults([row("e" * 40, "readme", ["README.md"])]),
                         "a commit outside the four work folders is out of scope")

    def test_history_before_the_rule_is_not_a_fault(self) -> None:
        old = row("f" * 40, "Pass 137", ["src/client/BagClient.luau"],
                  when=RULE_START - timedelta(minutes=1))
        self.assertEqual([], faults([old]), "a commit before the rule cannot be re-posted")
        self.assertEqual(1, len(audit([old])), "the audit still counts it")

    def test_older_than_the_window_is_out_of_scope(self) -> None:
        now = datetime(2026, 12, 12, 23, 0)
        old = row("9" * 40, "Pass 100", ["src/Config.luau"], when=now - timedelta(hours=25))
        self.assertEqual([], faults([old], now=now), "the window is the last 24 hours")

    def test_todays_pushes_post_a_heading(self) -> None:
        rows = log()
        if not rows:
            self.skipTest("%s is not in this clone, so there is no history to read" % REF)
        found = faults(rows)
        self.assertEqual([], found, "\n" + "\n".join(found))


def main() -> int:
    parser = argparse.ArgumentParser(description="List work commits with no board heading.")
    parser.add_argument("--audit", action="store_true",
                        help="include commits from before the rule was written")
    args = parser.parse_args()

    rows = log()
    if not rows:
        print("%s is not in this clone" % REF)
        return 2
    found = audit(rows) if args.audit else faults(rows)
    window = sum(1 for r in rows if datetime.now() - datetime.fromtimestamp(r["epoch"]) <= WINDOW)
    print("commits on %s in the last 24 hours: %d" % (REF, window))
    print("%s: %d" % ("audit" if args.audit else "faults", len(found)))
    for line in found:
        print(line)
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
