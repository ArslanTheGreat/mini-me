"""NPC pass 15 round 05: People.eyesOf guards descendant IsA inside pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass15Round05(unittest.TestCase):

    def test_eyesof_descendant_isa(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function eyesOf"):code.index("local function blinkEyes")]
            self.assertIn("local okGui, isGui = pcall(function()", block, path)
            self.assertIn('return d:IsA("GuiObject")', block, path)
            self.assertIn('if okGui and isGui and (d.Name == "EyeLeft" or d.Name == "EyeRight") then', block, path)


if __name__ == "__main__":
    unittest.main()
