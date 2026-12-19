"""NPC pass 14 round 12: TalkBox.panelOpen reads AbsoluteSize.Y through a finite helper"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass14Round12(unittest.TestCase):

    def test_panel_open_tall_helper(self) -> None:
        for path in (H.BETA / "client" / "TalkBox.luau", H.MAP / "Client" / "TalkBox.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function tallEnough"):code.index("local function bindRemote")]
            self.assertIn("local okSize, sy = pcall(function()", block, path)
            self.assertIn("return gui.AbsoluteSize.Y", block, path)
            self.assertIn("return okSize and type(sy) == \"number\" and sy == sy and math.abs(sy) ~= math.huge and sy > 200", block, path)
            # Pass 16 source commit aba5500e: the snipe frame IsA is guarded inside pcall.
            self.assertIn("local okFrame, isFrame = pcall(function()", block, path)
            self.assertIn("if okFrame and isFrame and frame.Visible and tallEnough(frame) then", block, path)
            # Pass 17 source commit f185fd21: the panel child IsA is guarded inside pcall.
            self.assertIn("local okChild, isChild = pcall(function()", block, path)
            self.assertIn("if okChild and isChild and child.Visible and tallEnough(child) then", block, path)
            self.assertNotIn("and child.AbsoluteSize.Y > 200", block, path)


if __name__ == "__main__":
    unittest.main()
