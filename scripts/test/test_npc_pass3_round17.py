"""NPC pass 3 round 17: duplicate quest prompts are cleaned up"""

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


class NpcPass3Round17(unittest.TestCase):
    def test_quest_prompt_children_cleaned(self) -> None:
        for path in (H.BETA / "server" / "Guidance.luau", H.MAP / "Server" / "Guidance.luau"):
            src = H.text(path)
            attach = src[src.index("local function attach("):src.index("local function bodyOf(")]
            self.assertIn("local children = {}", attach, path)
            self.assertIn("for _, child in ipairs(children) do", attach, path)
            self.assertIn('if child.Name == "QuestPrompt" then', attach, path)
            # Pass 17 source commit f185fd21: the child prompt IsA check is guarded inside pcall.
            self.assertIn("local okChild, isChild = pcall(function()", attach, path)
            self.assertIn('if okChild and isChild and prompt == nil then', attach, path)
            self.assertIn("child:Destroy()", attach, path)
            self.assertEqual(3, src.count('"Villager"'), path)


if __name__ == "__main__":
    unittest.main()
