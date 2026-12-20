"""NPC pass 70 round 03: cut_core names the live Cut core prompt."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass70_helpers as H

class NpcPass70Round03(unittest.TestCase):
    def test_round03(self) -> None:
        H.check_lines("Guidance",
            ('line = "Hold Cut core at the town bench.",',),
            ('line = "Hold CUT at the town bench.",',))

if __name__ == "__main__":
    unittest.main()
