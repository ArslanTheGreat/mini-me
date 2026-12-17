"""NPC pass 3 round 16: existing quest prompts are normalized and reused"""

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


class NpcPass3Round16(unittest.TestCase):
    def test_existing_quest_prompt_reused(self) -> None:
        for path in (H.BETA / "server" / "Guidance.luau", H.MAP / "Server" / "Guidance.luau"):
            src = H.text(path)
            attach = src[src.index("local function attach("):src.index("local function bodyOf(")]
            self.assertNotIn('if not inst or inst:FindFirstChild("QuestPrompt") then', attach, path)
            self.assertIn("if prompt then", attach, path)
            reuse = attach[attach.index("if prompt then"):attach.index("prompt = Instance.new")]
            self.assertIn('prompt.ActionText = "Accept quest"', reuse, path)
            self.assertIn("prompt.ObjectText = label", reuse, path)
            self.assertIn("prompt.HoldDuration = 0", reuse, path)
            self.assertIn("prompt.RequiresLineOfSight = false", reuse, path)
            self.assertIn("prompt.KeyboardKeyCode = Enum.KeyCode.G", reuse, path)
            self.assertIn("prompt.Enabled = false", reuse, path)
            self.assertEqual(3, src.count('"Villager"'), path)


if __name__ == "__main__":
    unittest.main()
