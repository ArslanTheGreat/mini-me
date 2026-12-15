"""Guard: every 12 Dec BETA save names a real commit, and the two capture notes exist.

The weekly roll-up used to say v300, v308, v332, v365 and v366 were "not recorded", and the queue
named two capture notes that were not in the repo. This test fails when one of those five rows
loses its commit, when the commit is not a real commit in this repo, or when either capture note
is missing.
"""
from __future__ import annotations

import re
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WEEK = ROOT / "docs" / "WEEK-2026-12-07.md"
VERSIONS = (300, 308, 332, 365, 366)
CAPTURE_NOTES = (
    "captures/p143/LEFTOVERS.md",
    "captures/p144/LANTERNS-SEAMS-FLICKER.md",
)
HASH = re.compile(r"`([0-9a-f]{7,40})`")


def row(text: str, version: int) -> str | None:
    prefix = "| BETA **%d** |" % version
    for line in text.splitlines():
        if line.startswith(prefix):
            return line
    return None


def faults(text: str, captures_root: Path = ROOT) -> list[str]:
    found: list[str] = []
    for version in VERSIONS:
        line = row(text, version)
        if line is None:
            found.append("no weekly row for BETA v%d" % version)
        elif "not recorded" in line.lower():
            found.append("BETA v%d still says not recorded" % version)
        elif not HASH.search(line):
            found.append("BETA v%d names no commit" % version)
    for name in CAPTURE_NOTES:
        if not (captures_root / name).is_file():
            found.append("%s is missing" % name)
    return found


def sample_rows() -> str:
    lines = ["| version | what | side | commit |", "|---|---|---|---|"]
    for version in VERSIONS:
        lines.append("| BETA **%d** | thing | build | `30fd8b5` |" % version)
    return "\n".join(lines)


class SaveGap(unittest.TestCase):
    def test_the_real_week_has_no_open_save_gap(self) -> None:
        found = faults(WEEK.read_text(encoding="utf-8"))
        self.assertEqual([], found, "\n" + "\n".join(found))

    def test_a_not_recorded_row_fails(self) -> None:
        text = sample_rows().replace("| BETA **332** | thing | build | `30fd8b5` |",
                                     "| BETA **332** | thing | build | not recorded |")
        found = faults(text)
        self.assertEqual(1, len(found), found)
        self.assertIn("BETA v332 still says not recorded", found[0])

    def test_a_row_with_no_commit_fails(self) -> None:
        text = sample_rows().replace("| BETA **300** | thing | build | `30fd8b5` |",
                                     "| BETA **300** | thing | build | see board |")
        found = faults(text)
        self.assertEqual(1, len(found), found)
        self.assertIn("BETA v300 names no commit", found[0])

    def test_a_missing_capture_note_fails(self) -> None:
        with tempfile.TemporaryDirectory() as hold:
            found = faults(sample_rows(), Path(hold))
        self.assertEqual(2, len(found), found)
        self.assertIn("captures/p143/LEFTOVERS.md is missing", found[0])
        self.assertIn("captures/p144/LANTERNS-SEAMS-FLICKER.md is missing", found[1])

    def test_every_hash_in_the_five_rows_is_a_real_commit(self) -> None:
        text = WEEK.read_text(encoding="utf-8")
        for version in VERSIONS:
            line = row(text, version)
            self.assertIsNotNone(line, "no weekly row for BETA v%d" % version)
            hashes = HASH.findall(line or "")
            self.assertTrue(hashes, "BETA v%d names no commit" % version)
            for short in hashes:
                result = subprocess.run(
                    ["git", "-C", str(ROOT), "cat-file", "-e", short + "^{commit}"],
                    stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False)
                self.assertEqual(0, result.returncode,
                                 "BETA v%d names %s, which is not a commit in this repo"
                                 % (version, short))

    def test_p145_capture_record_marks_the_architrave_reading_superseded(self) -> None:
        path = ROOT / "captures/p145/FLICKER-ARCHITRAVES-SHOPFRONT.md"
        self.assertTrue(path.is_file(), "the p145 capture record is missing")
        text = path.read_text(encoding="utf-8")
        self.assertIn("`533763f`", text)
        self.assertIn("Superseded by pass 146", text)
        self.assertIn("Edit only", text)
        self.assertIn("Compiled 2026-12-15", text)

    def test_capture_notes_name_their_saves(self) -> None:
        p143 = (ROOT / "captures/p143/LEFTOVERS.md").read_text(encoding="utf-8")
        for version in (365, 366, 367):
            self.assertIn("v%d" % version, p143)
        self.assertIn("Compiled 2026-12-15", p143)
        p144 = (ROOT / "captures/p144/LANTERNS-SEAMS-FLICKER.md").read_text(encoding="utf-8")
        self.assertIn("Compiled 2026-12-15", p144)
        self.assertIn("v371", p144)
        self.assertIn("W02 **v29**", p144)
        self.assertIn("W03 **v34**", p144)


if __name__ == "__main__":
    unittest.main()
