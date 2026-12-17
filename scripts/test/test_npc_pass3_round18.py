"""NPC pass 3 round 18: active starter quest prompts say Quest active"""

from __future__ import annotations

import math
import pathlib
import re
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass3Round18(unittest.TestCase):
    def test_quest_prompt_action_text_reflects_active(self) -> None:
        for path in (H.BETA / "server" / "Guidance.luau", H.MAP / "Server" / "Guidance.luau"):
            src = H.text(path)
            block = src[src.index("local function setPrompts"):src.index("local function reportLine")]
            self.assertIn("local offered = false", block, path)
            self.assertIn('"Quest active"', block, path)
            self.assertIn("prompt.ActionText = action", block, path)
            self.assertIn("prompt.Enabled = open", block, path)
            self.assertEqual(3, src.count('"Villager"'), path)


if __name__ == "__main__":
    unittest.main()
