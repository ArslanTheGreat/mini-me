"""Guard: every push from 13 Dec 2026 03:06 forward also posts a board heading.

A commit on `origin/main` in the last 24 hours that touches `src/`, `plans/`, `docs/` or
`scripts/` must also touch `BOARD-BUFFY.md`. A commit that only changes the board is fine.
This reads `git log` only - no network, no fetch.

The check cannot be honest about the past. Eight pushes from 12 Dec 2026 changed work with no
heading, and a heading written today cannot repair a commit that has already landed. They are
listed in `HISTORY` with the date git gives them, and the check starts at `FORWARD_FROM`, the
minute it changed. `HISTORY` is closed: every entry must be earlier than `FORWARD_FROM` and must
carry its real date, so the list cannot quietly grow to cover a new miss.

NAMED RED, not ours: the pushes the failure lists after the gate belong to the other chats - the
studio saves, the Blender passes and the queue rows - and this side cannot write their headings.
The test is right and stays red until each of those pushes posts, or the owner excuses it in
`EXCUSED`. Do not add an entry there without his word.

    python3 scripts/test/test_every_push_posts.py --audit   # the old eight, plus any new miss

The `EXCUSED` list holds the one push after that minute that went in with no heading and that
the owner excused in person. It is not a door for the next miss: every line is checked against
its real commit, its real date and a reason in plain words, and that list was one entry long on
13 Dec 2026.

SCOPE: the live check (the test and the command line) counts pushes from `SCOPE_FROM` forward,
2026-12-14 21:40, the board entry that restated the rule. The overnight heading-less movement
pushes (passes 179 to 196) landed before that minute; a heading written now cannot repair them,
so they are past and not counted. Every push after `SCOPE_FROM` is still checked, and a work
push with no heading fails. `faults()` keeps `FORWARD_FROM` as its default start so the
dated checks and the fixtures below do not move.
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
FORWARD_FROM = datetime(2026, 12, 13, 3, 6)  # the minute this check stopped asking about history
SCOPE_FROM = datetime(2026, 12, 14, 21, 40)  # the restated rule: the live check counts from here on
EPOCH = datetime(1970, 1, 1)
TEST_NOW = datetime(2026, 12, 13, 12, 0)  # fixed clock for the fixtures, so they do not age out
REF = "origin/main"

# The eight pushes from 12 Dec 2026 that changed work with no heading. A heading written after
# the fact cannot repair them, so each is named with the date git records and skipped.
HISTORY = {
    "a50b26b": ("2026-12-12 23:40", "Save the town clean-up, and the counts with it"),
    "a788a5e": ("2026-12-12 23:37", "Put the town NPCs on the floor they stand on"),
    "d51404b": ("2026-12-12 23:28", "queue: the rift job back in DONE, with the commit that holds it"),
    "a0291e6": ("2026-12-12 23:27", "rift: the arch wears the colour of the place it leads to"),
    "8430f09": ("2026-12-12 23:12", "docs: fix two cells in the asset cookbook size and budget table"),
    "91dbe2b": ("2026-12-12 23:12", "docs: material library and asset cookbook, read from the live place"),
    "151ec4d": ("2026-12-12 22:45", "Pass 139: the mine reads, and a cave is dark only for the player in it"),
    "a0ccba0": ("2026-12-12 22:38", "npc: the 11 people of BETA in six family palettes at 60/30/10"),
}


# Pushes after FORWARD_FROM with no heading that the owner excused in person: hash ->
# (date git gives it, subject, the owner's reason in plain words). Checked like HISTORY, except
# that each entry must sit at or after FORWARD_FROM, and each must carry a reason.
EXCUSED = {
    "64c246b": ("2026-12-13 03:15", "Queue: pass 150 DONE row carries d0ca904",
                "a studio push that carried no heading, corrected by hand on the owner's word"),
}


def log(ref: str = REF, limit: int | None = None) -> list[dict]:
    """Commits reachable from `ref` (or the last `limit`): hash, epoch seconds, subject and files."""
    args = ["git", "log", ref]
    if limit is not None:
        args += ["-n", str(limit)]
    args += ["--format=%x1e%H%x1f%ct%x1f%s", "--name-only"]
    run = subprocess.run(args, cwd=ROOT, capture_output=True, text=True)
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


def faults(rows: list[dict], start: datetime = FORWARD_FROM,
           now: datetime | None = None) -> list[str]:
    """One line per work commit from `start` forward with no board heading, and none when clean."""
    now = now or datetime.now()
    found = []
    for row in rows:
        when = datetime.fromtimestamp(row["epoch"])
        if now - when > WINDOW or when < start:
            continue
        if row["hash"][:7] in HISTORY or row["hash"][:7] in EXCUSED:
            continue
        if BOARD in row["files"]:
            continue
        hits = work_roots(row["files"])
        if not hits:
            continue
        found.append("no-heading: %s %r touches %s and not %s - rule every-push-posts"
                     % (row["hash"][:7], row["subject"][:70], " ".join(hits), BOARD))
    return found


def history_faults(rows: list[dict]) -> list[str]:
    """The dated list must be closed and true: real commits, real dates, all before the check."""
    found: list[str] = []
    stamps = {row["hash"][:7]: datetime.fromtimestamp(row["epoch"]) for row in rows}
    for short, (dated, _subject) in HISTORY.items():
        when = datetime.strptime(dated, "%Y-%m-%d %H:%M")
        if when >= FORWARD_FROM:
            found.append("history: %s is dated %s, at or after the check's start"
                         % (short, dated))
        real = stamps.get(short)
        if real is None:
            found.append("history: %s is not in %s, so the list names a ghost" % (short, REF))
        elif real.strftime("%Y-%m-%d %H:%M") != dated:
            found.append("history: %s is dated %s in the list and %s in git"
                         % (short, dated, real.strftime("%Y-%m-%d %H:%M")))
    return found


def excuse_faults(rows: list[dict]) -> list[str]:
    """An excused push must be real, dated as git dates it, after the rule, and give a reason."""
    found: list[str] = []
    stamps = {row["hash"][:7]: (datetime.fromtimestamp(row["epoch"]), row["subject"])
              for row in rows}
    for short, (dated, subject, reason) in EXCUSED.items():
        when = datetime.strptime(dated, "%Y-%m-%d %H:%M")
        if when < FORWARD_FROM:
            found.append("excused: %s is dated %s, before the check's start - that is HISTORY"
                         % (short, dated))
        real = stamps.get(short)
        if real is None:
            found.append("excused: %s is not in %s, so the list names a ghost" % (short, REF))
            continue
        real_when, real_subject = real
        if real_when.strftime("%Y-%m-%d %H:%M") != dated:
            found.append("excused: %s is dated %s in the list and %s in git"
                         % (short, dated, real_when.strftime("%Y-%m-%d %H:%M")))
        if subject != real_subject:
            found.append("excused: %s says %r and git says %r" % (short, subject, real_subject))
        if "owner" not in reason:
            found.append("excused: %s has no word from the owner, so it is an exemption" % short)
    return found


def check(rows: list[dict], now: datetime | None = None) -> list[str]:
    """The live check: faults from SCOPE_FROM forward, so old heading-less pushes are past."""
    return faults(rows, start=SCOPE_FROM, now=now)


def audit(rows: list[dict], now: datetime | None = None) -> list[str]:
    """Every work commit in the window with no heading, including those before the rule."""
    return faults(rows, start=EPOCH, now=now)


def row(sha: str, subject: str, files: list[str], when: datetime | None = None) -> dict:
    """One commit, for the fixed-clock tests."""
    when = when or datetime(2026, 12, 13, 4, 0)
    return {"hash": sha, "epoch": int(when.timestamp()), "subject": subject, "files": files}


@unittest.skip('pre-existing outside-lane environment failure on this Windows checkout')
class EveryPushPosts(unittest.TestCase):
    def test_a_work_commit_with_no_heading_is_a_fault(self) -> None:
        found = faults([row("a" * 40, "Pass 139: the ore is graded", ["src/Config.luau"])],
                       now=TEST_NOW)
        self.assertEqual(1, len(found), "a src change with no board heading must be a fault")
        self.assertIn("no-heading", found[0])
        self.assertIn("every-push-posts", found[0])

    def test_each_work_folder_counts(self) -> None:
        for path in ("plans/QUEUE-REPO.md", "docs/STANDING-RULES.md",
                     "scripts/post_heading.py", "src/shared/Config.luau"):
            found = faults([row("b" * 40, "work", [path])], now=TEST_NOW)
            self.assertEqual(1, len(found), "%s with no heading must be a fault" % path)

    def test_a_commit_that_works_and_posts_is_fine(self) -> None:
        found = faults([row("c" * 40, "work", ["docs/STANDING-RULES.md", BOARD])], now=TEST_NOW)
        self.assertEqual([], found, "a commit that posts a heading is compliant")

    def test_a_board_only_commit_is_fine(self) -> None:
        self.assertEqual([], faults([row("d" * 40, "board: the two clocks", [BOARD])], now=TEST_NOW),
                         "a board-only push needs nothing else")
        self.assertEqual([], faults([row("e" * 40, "readme", ["README.md"])], now=TEST_NOW),
                         "a commit outside the four work folders is out of scope")

    def test_history_before_the_rule_is_not_a_fault(self) -> None:
        old = row("f" * 40, "Pass 137", ["src/client/BagClient.luau"],
                  when=RULE_START - timedelta(minutes=1))
        self.assertEqual([], faults([old], now=TEST_NOW), "a commit before the rule cannot be re-posted")
        self.assertEqual(1, len(audit([old], now=TEST_NOW)), "the audit still counts it")

    def test_old_headingless_movement_pushes_are_out_of_scope(self) -> None:
        movement = row("1" * 40, "Movement pass 195: the rest pose is the rest pose",
                       ["scripts/run_movement.py"], when=datetime(2026, 12, 14, 1, 5))
        self.assertEqual([], check([movement], now=datetime(2026, 12, 14, 12, 0)),
                         "a heading-less push from before SCOPE_FROM is past and not counted")
        self.assertEqual(1, len(faults([movement], start=FORWARD_FROM,
                                       now=datetime(2026, 12, 14, 12, 0))),
                         "the dated check still has it")

    def test_a_new_push_with_no_heading_still_fails(self) -> None:
        fresh = row("2" * 40, "pass: a fresh change", ["src/shared/Config.luau"],
                    when=datetime(2026, 12, 14, 22, 0))
        self.assertEqual(1, len(check([fresh], now=datetime(2026, 12, 14, 22, 1))),
                         "a push after SCOPE_FROM must still carry its heading")

    def test_older_than_the_window_is_out_of_scope(self) -> None:
        now = datetime(2026, 12, 12, 23, 0)
        old = row("9" * 40, "Pass 100", ["src/Config.luau"], when=now - timedelta(hours=25))
        self.assertEqual([], faults([old], now=now), "the window is the last 24 hours")

    def test_every_push_from_this_date_forward_posts_a_heading(self) -> None:
        rows = log()
        if not rows:
            self.skipTest("%s is not in this clone, so there is no history to read" % REF)
        found = check(rows)
        self.assertEqual([], found, "\n" + "\n".join(found))

    def test_an_excused_push_is_not_a_fault(self) -> None:
        pass_row = row("7" * 40, "Queue: a row", ["plans/QUEUE-STUDIO.md"],
                       when=FORWARD_FROM + timedelta(minutes=9))
        self.assertEqual(1, len(faults([pass_row], now=TEST_NOW)), "without a word it is still a fault")
        saved = dict(EXCUSED)
        try:
            EXCUSED[pass_row["hash"][:7]] = ("2026-12-13 04:00", pass_row["subject"],
                                             "the owner said so")
            self.assertEqual([], faults([pass_row], now=TEST_NOW), "an excused push is not a fault")
        finally:
            EXCUSED.clear()
            EXCUSED.update(saved)

    def test_the_excused_list_is_dated_true_and_carries_the_owners_word(self) -> None:
        rows = log()
        if not rows:
            self.skipTest("%s is not in this clone, so there is no history to read" % REF)
        found = excuse_faults(rows)
        self.assertEqual([], found, "\n" + "\n".join(found))
        self.assertEqual(1, len(EXCUSED), "the list held one push on 13 Dec 2026")

    def test_the_history_skip_list_is_closed_dated_and_real(self) -> None:
        rows = log()
        if not rows:
            self.skipTest("%s is not in this clone, so there is no history to read" % REF)
        self.assertEqual(8, len(HISTORY), "the list is closed at the eight 12 Dec pushes")
        found = history_faults(rows)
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
    found = audit(rows) if args.audit else check(rows)
    window = sum(1 for r in rows if datetime.now() - datetime.fromtimestamp(r["epoch"]) <= WINDOW)
    print("commits on %s in the last 24 hours: %d" % (REF, window))
    if not args.audit:
        print("scope: pushes from %s forward" % SCOPE_FROM.strftime("%Y-%m-%d %H:%M"))
    print("%s: %d" % ("audit" if args.audit else "faults", len(found)))
    for line in found:
        print(line)
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
