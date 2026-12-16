"""Movement audit pass 1 round 14: the MOVE-POSE notes match the current eight-direction tables.

Test only; no Studio Play claim.
"""
from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DOC = ROOT / "docs" / "MOVE-POSE.md"
POSE = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "MovePose.luau"

ANGLE_ROW = re.compile(
    r"^\s*(\w+)\s*=\s*\{\s*yaw\s*=\s*(-?\d+),\s*lean\s*=\s*(-?\d+),\s*bank\s*=\s*(-?\d+),"
    r"\s*waist\s*=\s*(-?\d+),\s*armOpen\s*=\s*(-?\d+),\s*stride\s*=\s*([\d.]+)\s*\}",
    re.MULTILINE,
)


class MovementPass1Round14Test(unittest.TestCase):
    def test_eight_direction_and_formula_notes_match_movepose(self) -> None:
        doc = DOC.read_text(encoding="utf-8")
        code = POSE.read_text(encoding="utf-8")
        rows = {name: (int(yaw), int(lean), int(bank), int(waist), int(arm_open), float(stride))
                for name, yaw, lean, bank, waist, arm_open, stride in ANGLE_ROW.findall(code)}
        self.assertEqual(8, len(rows))
        for name, (yaw, lean, bank, waist, arm_open, stride) in rows.items():
            pattern = re.compile(
                r"^\|\s*%s\s*\|\s*[+-]?%d\s*\|\s*[+-]?%d\s*\|\s*[+-]?%d\s*\|\s*[+-]?%d\s*\|\s*[+-]?%d\s*\|\s*%s\s*\|$"
                % (name, yaw, lean, bank, waist, arm_open, re.escape(f"{stride:.2f}")), re.M)
            self.assertRegex(doc, pattern, "the eight-direction row for %s is stale" % name)
        for needle in ("| 18 (walk) and below | 3 |", "| 20 | 3.8 |", "| 22 | 5.5 |",
                       "| 24 | 7.2 |", "| 26 (sprint) and above | 8 |"):
            self.assertIn(needle, doc, "the lean-per-speed table is stale: " + needle)
        self.assertIn("9 degrees", doc)
        self.assertIn("2 degrees", doc)
        for needle in ("0.30 s", "0.35 s", "0.45 s"):
            self.assertIn(needle, doc, "the ease table is stale: " + needle)
        for gone in ("MovePose.apply(joints, state)", "MovePose.write(joint, target)",
                     "MovePose.bind(character)"):
            self.assertNotIn(gone, doc, "the notes still describe the removed joint-write seam: " + gone)


if __name__ == "__main__":
    unittest.main()
