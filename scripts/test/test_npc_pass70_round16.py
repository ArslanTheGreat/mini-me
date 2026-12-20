"""NPC pass 70 round 16: timing and repeats for a phone player."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass70_helpers as H

class NpcPass70Round16(unittest.TestCase):
    def test_round16(self) -> None:
        report = H.audit_report()
        self.assertEqual(report["faults"]["timing_repeat"], [])
        self.assertEqual(report["open_count"], 0)
        dup = H.run_guidance_queue(["A", "B", "B"])
        self.assertEqual(dup["events"], ["A", "B"])
        self.assertEqual(dup["queued"], ["B"])
        later = H.run_guidance_queue(["A", "B", "B", "C"])
        self.assertEqual(later["events"], ["A", "B", "C"])
        self.assertEqual(later["queued"], ["B", "C"])
        self.assertEqual(H.ready_rejoin_model(False)["fired"], 1)
        self.assertEqual(H.ready_rejoin_model(True)["fired"], 0)

if __name__ == "__main__":
    unittest.main()
