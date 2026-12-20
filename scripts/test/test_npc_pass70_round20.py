"""NPC pass 70 round 20: full pass 70 contract and close-out mirrors."""
from __future__ import annotations
import json, unittest
from scripts.test import npc_pass70_helpers as H

class NpcPass70Round20(unittest.TestCase):
    def test_round20(self) -> None:
        report = H.audit_report()
        self.assertEqual(report["open_count"], 0)
        self.assertEqual(report["total"], 185)
        self.assertTrue(all(v["identical"] for v in report["pairs"].values()))
        self.assertTrue((H.ROOT / "docs" / "NPC-TEXT-AUDIT.md").exists())
        owner = (H.ROOT / "docs" / "OWNER-DECISIONS.md").read_text(encoding="utf-8")
        for n in range(1, 5):
            self.assertIn(f"TEXT-NPC-{n}", owner)
        for n in range(1, 21):
            p = H.ROOT / "scripts" / "test" / f"test_npc_pass70_round{n:02d}.py"
            self.assertTrue(p.exists(), p)
        ledger = (H.ROOT / "docs" / "PROOF-LEDGER.md").read_text(encoding="utf-8")
        self.assertGreaterEqual(ledger.count("| npc pass 70 |"), 20)
        board = (H.ROOT / "BOARD-BUFFY.md").read_text(encoding="utf-8")
        self.assertIn("FROM: BUCK", board[:1000])

if __name__ == "__main__":
    unittest.main()
