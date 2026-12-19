"""World pass 15 round 6: GuidePanel.draw guards row.girls table.

Fresh fault: draw looped ipairs(row.girls) for every guide row, so a malformed girls field errored the whole page instead of drawing an empty row."""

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
            self.assertIn('local rowGirls = if type(row.girls) == "table" then row.girls else {}', block, str(p))
            self.assertIn('for _, girl in ipairs(rowGirls) do', block, str(p))
            self.assertNotIn('for _, girl in ipairs(row.girls) do', block, str(p))
            self.assertLess(block.index('local rowGirls ='), block.index('ipairs(rowGirls)'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
