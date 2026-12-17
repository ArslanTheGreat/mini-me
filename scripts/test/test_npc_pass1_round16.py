"""NPC pass 1 round 16: Guidance quest prompts never reveal the giver's name."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass1Round16(unittest.TestCase):
    def test_quest_prompts_are_generic(self) -> None:
        for branch in (H.BETA / "server" / "Guidance.luau", H.MAP / "Server" / "Guidance.luau"):
            source = H.text(branch)
            self.assertNotIn('{ bodyOf(marlow), "Marlow" }', source)
            self.assertNotIn('{ bodyOf(sedge), "Sedge" }', source)
            self.assertNotIn('{ bodyOf(bram), "Bram" }', source)
            self.assertEqual(3, source.count('"Villager"'), branch)
        self.assertIn('prompt.ObjectText = label', H.text(H.BETA / "server" / "Guidance.luau"))


if __name__ == "__main__":
    unittest.main()
