"""VillageReveal.show guards Config.gradeNames table.

Fresh fault: show looped ipairs(Config.gradeNames) and read #Config.gradeNames raw, so a missing or malformed grade list errored the reveal card.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / 'projects/hidden-gems-beta/src/client/VillageReveal.luau'
M = ROOT / 'projects/hidden-gems/Client/VillageReveal.luau'


class T(unittest.TestCase):
    def test_show_guards_grade_names_table(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index('local function show('):s.index('isDropToast')]
            self.assertIn('\tlocal gradeNames = if type(Config.gradeNames) == "table" then Config.gradeNames else {}\n\tlocal gradeRung = 1\n\tfor index, name in ipairs(gradeNames) do', block, str(p))
            self.assertIn('tostring(#gradeNames)', block, str(p))
            self.assertLess(block.index('gradeNames'), block.index('for index, name in ipairs(gradeNames) do'), str(p))
            self.assertLess(block.index('tostring(#gradeNames)'), block.index('portraitGradient.Color'), str(p))
            self.assertNotIn('ipairs(Config.gradeNames)', block, str(p))
            self.assertNotIn('#Config.gradeNames', block, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
