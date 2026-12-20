"""NPC pass 70 round 14: talk box 320 px fit."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass70_helpers as H

class NpcPass70Round14(unittest.TestCase):
    def test_round14(self) -> None:
        report = H.audit_report()
        self.assertEqual(report["open_count"], 0)
        fit = report["fit"]
        self.assertEqual(fit["rows"], 63)
        self.assertEqual(fit["max_chars"], 45)
        self.assertEqual(fit["over_46"], [])
        self.assertTrue(fit["fits_scaled"])
        self.assertGreaterEqual(fit["scaled_size_third"], 10.0)
        self.assertEqual(fit["row_width"], 272.0)
        self.assertEqual(fit["row_width_third"], 234.0)

if __name__ == "__main__":
    unittest.main()
