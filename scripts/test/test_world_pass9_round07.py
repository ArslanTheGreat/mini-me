"""World pass 9 round 7: GemkinPanel openPanel guards a non-string answer.line."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GemkinPanel.luau"
M = ROOT / "projects" / "hidden-gems" / "Client" / "GemkinPanel.luau"


class T(unittest.TestCase):
    def test_open_panel_only_uses_string_line(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn('note.Text = type(answer.line) == "string" and answer.line or string.format("%d Gemkin in your bag", #gemkinRows(answer))', s, str(p))
            self.assertNotIn("note.Text = answer.line or", s, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
