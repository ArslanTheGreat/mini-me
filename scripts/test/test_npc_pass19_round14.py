"""NPC pass 19 round 14: TalkBox.giveWalkBack reads the WalkSpeed for TalkWalk inside pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass19Round14(unittest.TestCase):

    def test_give_walk_back_talk_walk_pcall(self) -> None:
        for path in (H.BETA / "client" / "TalkBox.luau", H.MAP / "Client" / "TalkBox.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function giveWalkBack"):code.index("function TalkBox.hide")]
            self.assertIn("local okWalk, speed = pcall(function()", block, path)
            self.assertIn("return hum.WalkSpeed", block, path)
            self.assertIn("if okWalk and type(speed) == \"number\" and speed == speed and math.abs(speed) ~= math.huge then", block, path)
            self.assertIn('box:SetAttribute("TalkWalk", walk)', block, path)
            self.assertNotIn('box:SetAttribute("TalkWalk", hum and hum.WalkSpeed or -1)', block, path)


if __name__ == "__main__":
    unittest.main()
