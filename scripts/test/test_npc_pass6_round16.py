"""NPC pass 6 round 16: Guidance setPrompts prunes destroyed prompts"""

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


class NpcPass6Round16(unittest.TestCase):

    def test_prune_prompts(self) -> None:
        for path in (H.BETA / "server" / "Guidance.luau", H.MAP / "Server" / "Guidance.luau"):
            src = H.text(path)
            block = src[src.index("local function setPrompts"):src.index("local function reportLine")]
            self.assertIn("for index = #prompts, 1, -1 do", block, path)
            self.assertIn("if not prompt.Parent then", block, path)
            self.assertIn("table.remove(prompts, index)", block, path)
            self.assertIn("prompt.ActionText = action", block, path)
            self.assertIn("prompt.Enabled = open", block, path)
            self.assertEqual(3, src.count('"Villager"'), path)


if __name__ == "__main__":
    unittest.main()
