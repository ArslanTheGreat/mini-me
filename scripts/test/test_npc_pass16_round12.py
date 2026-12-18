"""NPC pass 16 round 12: TalkBox.panelOpen guards the panel Gui IsA inside pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass16Round12(unittest.TestCase):

    def test_panel_gui_pcall(self) -> None:
        for path in (H.BETA / "client" / "TalkBox.luau", H.MAP / "Client" / "TalkBox.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function panelOpen"):code.index("local function bindRemote")]
            self.assertIn("local okGui, isGui = pcall(function()", block, path)
            self.assertIn('return gui:IsA("ScreenGui")', block, path)
            self.assertIn("if okGui and isGui then", block, path)


if __name__ == "__main__":
    unittest.main()
