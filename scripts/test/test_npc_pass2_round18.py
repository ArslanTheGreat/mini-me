"""NPC pass 2 round 18: Guidance quest prompts use G so E always talks to the person."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass2Round18(unittest.TestCase):
    def test_quest_prompt_uses_g_key(self) -> None:
        for path in (H.BETA / "server" / "Guidance.luau", H.MAP / "Server" / "Guidance.luau"):
            src = H.text(path)
            attach = src[src.index("local function attach("):src.index("local function bodyOf(")]
            self.assertIn("prompt.ActionText = \"Accept quest\"", attach, path)
            self.assertIn("prompt.ObjectText = label", attach, path)
            self.assertIn("prompt.KeyboardKeyCode = Enum.KeyCode.G", attach, path)
            self.assertEqual(3, src.count('"Villager"'), path)


if __name__ == "__main__":
    unittest.main()
