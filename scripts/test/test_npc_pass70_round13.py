"""NPC pass 70 round 13: absent things, removed Glimmer and live prompt words."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass70_helpers as H

class NpcPass70Round13(unittest.TestCase):
    def test_round13(self) -> None:
        report = H.audit_report()
        self.assertEqual(report["faults"]["missing_thing"], [])
        self.assertEqual(report["faults"]["prompt_mismatch"], [])
        self.assertEqual(report["open_count"], 0)
        texts = " ".join(item["text"] for item in report["items"])
        self.assertNotIn("Glimmer", texts)
        self.assertIn("Mine the glowing rock three times.", texts)
        self.assertIn("Tap Take core on the floating core.", texts)
        self.assertIn("Hold Cut core at the town bench.", texts)
        self.assertIn("Press Summon at the Deep Well in town.", texts)

if __name__ == "__main__":
    unittest.main()
