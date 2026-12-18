"""World pass 12 round 12: BagClient requires SnipeHud to be a GuiObject.

Fresh fault: BagClient only checked that SnipeHud existed, then read AbsoluteSize and parented
frames to it; a Folder or other non-GUI named SnipeHud errored the bag setup.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "BagClient.luau"
M = ROOT / "projects" / "hidden-gems" / "Client" / "BagClient.luau"


class T(unittest.TestCase):
    def test_snipehud_must_be_guiobject(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn('if not snipe or not snipe:IsA("GuiObject") then', s, str(p))
            self.assertNotIn("if not snipe then\n\treturn \"BagClient: no SnipeHud\"", s, str(p))
            self.assertLess(s.index('local snipe = gui:WaitForChild("SnipeHud", 30)'), s.index('if not snipe or not snipe:IsA("GuiObject") then'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
