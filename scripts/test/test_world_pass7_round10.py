"""World pass 7 round 10: GuidePanel must reject non-finite or unknown floor pages from attributes."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GuidePanel.luau"
M = ROOT / "projects" / "hidden-gems" / "Client" / "GuidePanel.luau"

class T(unittest.TestCase):
    def test_open_panel_accepts_only_known_finite_pages(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("openPanel = function(floor)"):s.index("local function syncEdge()")]
            self.assertIn('type(floor) == "number" and floor == floor and floor ~= math.huge and floor ~= -math.huge and Guidebook.floors[floor] ~= nil', block, str(p))
            self.assertIn("page = floor", block, str(p))
            self.assertNotIn("if floor then\n\t\tpage = floor\n\tend", block, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))

if __name__ == "__main__":
    unittest.main()
