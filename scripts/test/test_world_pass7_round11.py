"""World pass 7 round 11: TalkBox must hide when a guide/gemkin/settings panel opens over it."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "TalkBox.luau"
M = ROOT / "projects" / "hidden-gems" / "Client" / "TalkBox.luau"

class T(unittest.TestCase):
    def test_panel_open_checks_edge_menu_and_new_frames(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("local function panelOpen(): boolean"):s.index("local function watch()")]
            self.assertIn('local edge = playerGui:GetAttribute("EdgeMenu")', block, str(p))
            self.assertIn('if type(edge) == "string" and edge ~= "" then', block, str(p))
            self.assertIn('"HG_Guidebook"', block, str(p))
            self.assertIn('"HG_Gemkin"', block, str(p))
            self.assertIn('"HG_Settings"', block, str(p))
            self.assertIn("snipe:FindFirstChild(name, true)", block, str(p))
            self.assertIn("return true", block, str(p))
            self.assertIn("local panels = {", s, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))

if __name__ == "__main__":
    unittest.main()
