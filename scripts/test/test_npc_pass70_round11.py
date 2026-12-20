"""NPC pass 70 round 11: spelling audit and typo detector."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass70_helpers as H

A = H.A
class NpcPass70Round11(unittest.TestCase):
    def test_round11(self) -> None:
        report = H.audit_report()
        self.assertEqual(report["faults"]["spelling"], [])
        self.assertEqual(report["open_count"], 0)
        bad = A.spelling_faults(["recieve the grain", "teh well"])
        self.assertEqual(len(bad), 2)

if __name__ == "__main__":
    unittest.main()
