"""NPC pass 70 round 12: placeholder and duplicate-dialog checks."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass70_helpers as H

A = H.A
class NpcPass70Round12(unittest.TestCase):
    def test_round12(self) -> None:
        report = H.audit_report()
        self.assertEqual(report["faults"]["placeholder"], [])
        self.assertEqual(report["faults"]["duplicate_dialog"], [])
        self.assertEqual(report["open_count"], 0)
        bad = A.placeholder_faults(["TODO seam", "%s shards", "nil"])
        self.assertEqual(len(bad), 3)

if __name__ == "__main__":
    unittest.main()
