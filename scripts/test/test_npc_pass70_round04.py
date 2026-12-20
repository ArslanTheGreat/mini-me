"""NPC pass 70 round 04: first_girl names the live Summon prompt."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass70_helpers as H

class NpcPass70Round04(unittest.TestCase):
    def test_round04(self) -> None:
        H.check_lines("Guidance",
            ('line = "Press Summon at the Deep Well in town.",',),
            ('line = "Make a pull at the Deep Well in town.",',))

if __name__ == "__main__":
    unittest.main()
