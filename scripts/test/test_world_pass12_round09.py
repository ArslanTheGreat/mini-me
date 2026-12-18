"""World pass 12 round 9: HudClient panel drops non-string line entries.

Fresh fault: panel() accepted a table of lines but table.concat errored when one entry was a
boolean or table, so a bad line broke the whole bench panel.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "HudClient.luau"
M = ROOT / "projects" / "hidden-gems" / "Client" / "HudClient.luau"


class T(unittest.TestCase):
    def test_panel_filters_line_entries(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("local function panel(title, lines)"):s.index("local close = CloseButton.make(p)")]
            self.assertIn("local safeLines = {}", block, str(p))
            self.assertIn('if type(line) == "string" or type(line) == "number" then', block, str(p))
            self.assertIn("table.insert(safeLines, tostring(line))", block, str(p))
            self.assertIn("lines = safeLines", block, str(p))
            self.assertLess(block.index("local safeLines = {}"), block.index("lines = safeLines"), str(p))
            self.assertLess(block.index("lines = safeLines"), block.index("body.Text = table.concat(lines"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
