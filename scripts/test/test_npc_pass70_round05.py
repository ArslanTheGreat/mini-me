"""NPC pass 70 round 05: Sedge says Shards open the Deep Well, not Lumen."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass70_helpers as H

class NpcPass70Round05(unittest.TestCase):
    def test_round05(self) -> None:
        H.check_lines("TownFolk",
            ('"Shards open the Deep Well."',),
            ('"Lumen opens the Deep Well."',))
        self.assertEqual(H.audit_report()["faults"]["missing_thing"], [])

if __name__ == "__main__":
    unittest.main()
