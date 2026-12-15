"""Guard: every row of the proof contract names a real commit, and a real number.

`docs/PROOF-CONTRACT.md` holds the jobs that landed and were measured. This test reads the table,
checks that each id is there, that the commit in each row resolves to a commit in this repo or is a
named build-chat commit the row says is missing, that the row carries a number, and that it says
what it does not prove.

It also holds the outside asset row in `docs/ASSET-REGISTER.md`: the grab3d pickaxe must keep its
licence and its triangle count, so it cannot be placed in the place unrecorded.
"""
from __future__ import annotations

import re
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CONTRACT = ROOT / "docs" / "PROOF-CONTRACT.md"
REGISTER = ROOT / "docs" / "ASSET-REGISTER.md"

IDS = ("arm-carries-swing", "creature-walk", "lion-walk", "lantern-up-first",
       "movement-proven", "pickaxe-swing-proven", "seams-finder", "board-answers",
       "wind-v666", "landing-mark-v666", "sprint-arm-v666")
HASH = re.compile(r"^`([0-9a-f]{7,40})`$")
# Build-chat commits that this repo does not hold. A row may name one only when its
# "does not prove" cell says so, so the missing code stays visible.
BUILD_CHAT = {"9695ad5"}


def text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def rows() -> list[list[str]]:
    """Every six-cell row of the Rows table, in file order."""
    found = re.search(r"^## Rows$(.*?)^## ", text(CONTRACT), re.S | re.M)
    if not found:
        raise AssertionError("the Rows table is missing from PROOF-CONTRACT.md")
    table = []
    for line in found.group(1).splitlines():
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) != 5 or cells[0] in ("id", "") or set(cells[0]) <= set("- "):
            continue
        table.append(cells)
    if not table:
        raise AssertionError("the Rows table in PROOF-CONTRACT.md is empty")
    return table


def commit_exists(sha: str) -> bool:
    done = subprocess.run(["git", "-C", str(ROOT), "cat-file", "-e", sha + "^{commit}"],
                          capture_output=True, text=True)
    return done.returncode == 0


class ProofContract(unittest.TestCase):
    def test_every_row_is_there_once(self) -> None:
        found = [row[0] for row in rows()]
        self.assertEqual(sorted(IDS), sorted(found))

    def test_every_commit_is_in_this_repo_or_a_named_build_chat_commit(self) -> None:
        for row in rows():
            with self.subTest(row[0]):
                match = HASH.match(row[3])
                self.assertIsNotNone(match, "%s: commit is not one backticked hash: %r"
                                     % (row[0], row[3]))
                sha = match.group(1)
                if sha in BUILD_CHAT:
                    self.assertIn("build-chat commit", row[4].lower(),
                                  "%s names a build-chat commit but does not say so" % row[0])
                else:
                    self.assertTrue(commit_exists(sha),
                                    "%s names %s, which is not in this repo" % (row[0], row[3]))

    def test_every_row_carries_a_number_and_says_what_it_does_not_prove(self) -> None:
        for row in rows():
            with self.subTest(row[0]):
                self.assertTrue(re.search(r"\d", row[2]), "%s has no measured number" % row[0])
                self.assertGreater(len(row[4]), 20, "%s says nothing it does not prove" % row[0])
                self.assertNotIn("TODO", text(CONTRACT))

    def test_the_outside_pickaxe_keeps_its_licence_and_its_triangles(self) -> None:
        register = text(REGISTER)
        self.assertIn("grab3d.com/models/tools/pickaxe", register)
        self.assertIn("5,640", register, "the triangle count must stay beside the asset")
        self.assertIn("CC0 1.0", register)
        self.assertIn("https://grab3d.com/dl/pickaxe/pickaxe.glb", register)


if __name__ == "__main__":
    unittest.main()
