"""NPC pass 70 round 01: first_seam names the live Mine prompt."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass70_helpers as H

class NpcPass70Round01(unittest.TestCase):
    def test_round01(self) -> None:
        H.check_lines("Guidance",
            ('line = "Mine the glowing rock three times.",',),
            ('line = "Swing the glowing rock three times.",',))

if __name__ == "__main__":
    unittest.main()
