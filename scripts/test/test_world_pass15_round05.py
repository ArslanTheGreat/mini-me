"""World pass 15 round 5: GuidePanel.draw guards Config.gradeNames table.

Fresh fault: draw indexed Config.gradeNames[row.tier] raw, so a missing or malformed grade list errored the guidebook page build."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / 'projects/hidden-gems-beta/src/client/GuidePanel.luau'
M = ROOT / 'projects/hidden-gems/Client/GuidePanel.luau'


class T(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index('draw = function()'):s.index('buyFloor = function(floor)')]
            self.assertIn('local gradeNames = if type(Config.gradeNames) == "table" then Config.gradeNames else {}', block, str(p))
            self.assertIn('local grade = gradeNames[row.tier] or tostring(row.tier)', block, str(p))
            self.assertNotIn('Config.gradeNames[row.tier]', block, str(p))
            self.assertLess(block.index('local gradeNames ='), block.index('gradeNames[row.tier]'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
