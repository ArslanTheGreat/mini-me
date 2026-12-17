"""NPC pass 6 round 19: Guidance attach avoids duplicate prompt entries"""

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


class NpcPass6Round19(unittest.TestCase):

    def test_no_duplicate_prompts(self) -> None:
        for path in (H.BETA / "server" / "Guidance.luau", H.MAP / "Server" / "Guidance.luau"):
            src = H.text(path)
            attach = src[src.index("local function attach("):src.index("local function bodyOf(")]
            self.assertGreaterEqual(attach.count("if table.find(prompts, prompt) == nil then"), 2, path)
            self.assertGreaterEqual(attach.count("table.insert(prompts, prompt)"), 2, path)
            self.assertIn("if not wired[prompt] then", attach, path)
            self.assertGreaterEqual(attach.count("Guidance.accept(player)"), 2, path)
            self.assertEqual(3, src.count('"Villager"'), path)


if __name__ == "__main__":
    unittest.main()
