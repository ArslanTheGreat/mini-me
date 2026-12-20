"""NPC pass 70 round 10: complete NPC text inventory from real source."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass70_helpers as H

class NpcPass70Round10(unittest.TestCase):
    def test_round10(self) -> None:
        report = H.audit_report()
        self.assertEqual(report["total"], 185)
        self.assertEqual(report["unique_text"], 176)
        self.assertEqual(report["by_category"], {
            "greetings": 57, "name cap": 12, "hints": 51, "deep well lines": 39,
            "error-ish": 16, "refusal": 8, "away and return": 2,
        })
        self.assertEqual(report["open_count"], 0)
        self.assertEqual(len(report["items"]), 185)

if __name__ == "__main__":
    unittest.main()
