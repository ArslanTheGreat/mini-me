"""NPC pass 70 round 02: take_core names the live Take core prompt."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass70_helpers as H

class NpcPass70Round02(unittest.TestCase):
    def test_round02(self) -> None:
        H.check_lines("Guidance",
            ('line = "Tap Take core on the floating core.",',),
            ('line = "Tap TAKE on the floating core.",',))

if __name__ == "__main__":
    unittest.main()
