"""NPC pass 17 round 11: TalkBox.panelOpen guards the panel child IsA check inside pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass17Round11(unittest.TestCase):

    def test_panel_open_child_isa_pcall(self) -> None:
        for path in (H.BETA / "client" / "TalkBox.luau", H.MAP / "Client" / "TalkBox.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function panelOpen"):code.index("local function bindRemote")]
            loop = block[block.index("for _, child in ipairs(gui:GetDescendants()) do"):]
            self.assertIn("local okChild, isChild = pcall(function()", loop, path)
            self.assertIn('return child:IsA("GuiObject")', loop, path)
            self.assertIn("if okChild and isChild and child.Visible and tallEnough(child) then", loop, path)
            self.assertNotIn('if child:IsA("GuiObject") and child.Visible and tallEnough(child) then', loop, path)


if __name__ == "__main__":
    unittest.main()
