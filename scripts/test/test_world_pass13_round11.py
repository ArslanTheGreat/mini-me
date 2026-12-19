"""World pass 13 round 11: TravelDoorsClient.showLine requires a string text.

Fresh fault: showLine assigned label.Text = text without checking the type, so a non-string
message errored the refusal line instead of showing the fallback.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "TravelDoorsClient.luau"
M = ROOT / "projects" / "hidden-gems" / "Client" / "Top" / "TravelDoorsClient.luau"


class T(unittest.TestCase):
    def test_show_line_guards_non_string(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("local function showLine(text: string)"):s.index("TeleportService.TeleportInitFailed")]
            guard = 'local shown = if type(text) == "string" then text else FALLBACK'
            self.assertIn(guard, block, str(p))
            self.assertIn("label.Text = shown", block, str(p))
            self.assertNotIn("label.Text = text", block, str(p))
            self.assertLess(block.index(guard), block.index("local old ="), str(p))
        self.assertIn('local shown = if type(text) == "string" then text else FALLBACK',
                      B.read_text(encoding="utf-8"))
        self.assertIn('local shown = if type(text) == "string" then text else FALLBACK',
                      M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
