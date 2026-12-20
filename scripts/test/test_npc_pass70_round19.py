"""NPC pass 70 round 19: taste calls on Arslan's decisions page."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass70_helpers as H

OWNER = H.ROOT / "docs" / "OWNER-DECISIONS.md"
class NpcPass70Round19(unittest.TestCase):
    def test_round19(self) -> None:
        self.assertTrue(OWNER.exists())
        text = OWNER.read_text(encoding="utf-8")
        self.assertIn("NPC Audit Pass 70", text)
        self.assertIn("Total decisions: **33**", text)
        for n in range(1, 5):
            self.assertIn(f'<a id="TEXT-NPC-{n}"></a>', text)
            self.assertIn(f"TEXT-NPC-{n}", text)
        self.assertIn("**Recommendation:**", text[text.index('id="TEXT-NPC-1"'):])
        self.assertGreaterEqual(text.count("**Recommendation:**"), 32 - 16)

if __name__ == "__main__":
    unittest.main()
