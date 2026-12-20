"""NPC pass 70 round 15: 18 character speaker name cap."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass70_helpers as H

class NpcPass70Round15(unittest.TestCase):
    def test_round15(self) -> None:
        report = H.audit_report()
        self.assertEqual(report["open_count"], 0)
        cap = report["name_cap"]
        self.assertEqual(cap["MAX_NAME"], 18)
        self.assertEqual(cap["lines"], 12)
        self.assertEqual(cap["max_name_chars"], 8)
        self.assertEqual(cap["over_cap"], [])
        self.assertEqual(cap["fallback"], "Villager")
        self.assertEqual(len(cap["long_example_active"]), 18)
        self.assertTrue(cap["long_example_active"].endswith("..."))
        src = H.same_copy("TalkBox")
        self.assertIn("local MAX_NAME = 18", src)
        self.assertIn("shownName = shortName(name)", src)

if __name__ == "__main__":
    unittest.main()
