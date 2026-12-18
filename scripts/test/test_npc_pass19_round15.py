"""NPC pass 19 round 15: TalkBox.humanoid reads player.Character inside pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass19Round15(unittest.TestCase):

    def test_humanoid_character_read_pcall(self) -> None:
        for path in (H.BETA / "client" / "TalkBox.luau", H.MAP / "Client" / "TalkBox.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function humanoid"):code.index("local function finiteNumber")]
            self.assertIn("local okRead, character = pcall(function()", block, path)
            self.assertIn("return player.Character", block, path)
            self.assertIn("if not okRead then", block, path)
            self.assertIn("if not character then", block, path)
            self.assertIn("local okChar, hum = pcall(function()", block, path)
            self.assertNotIn("local character = player.Character", block, path)


if __name__ == "__main__":
    unittest.main()
