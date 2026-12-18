"""World pass 11 round 20: HudClient panel rejects non-string titles and non-table lines.

Fresh fault: the public HG_panel entry concatenated title and table.concat(lines) without type
checks, so a nil/number title or nil/string lines errored or produced a bad panel name.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "HudClient.luau"
M = ROOT / "projects" / "hidden-gems" / "Client" / "HudClient.luau"


class T(unittest.TestCase):
    def test_panel_guards_title_and_lines(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("local function panel(title, lines)"):s.index("_G.HG_panel = panel")]
            tguard = 'if type(title) ~= "string" then\n\t\ttitle = "Panel"\n\tend'
            lguard = "if type(lines) ~= \"table\" then\n\t\tlines = {}\n\tend"
            self.assertIn(tguard, block, str(p))
            self.assertIn(lguard, block, str(p))
            self.assertLess(block.index(tguard), block.index('p.Name = "Panel " .. title'), str(p))
            self.assertLess(block.index(lguard), block.index("table.concat(lines"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
