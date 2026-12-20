"""NPC pass 70 round 09: DeepWell default role and duplicate label match live values."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass70_helpers as H

class NpcPass70Round09(unittest.TestCase):
    def test_round09(self) -> None:
        H.check_lines("DeepWellClient",
            ('label(card, "CUTTER"', '"DUPLICATE  +25 SHARDS"'),
            ('label(card, "MINER"', '"DUPLICATE +25 SHARDS"'))
        report = H.audit_report()
        self.assertEqual(report["faults"]["missing_thing"], [])
        self.assertEqual(report["open_count"], 0)

if __name__ == "__main__":
    unittest.main()
