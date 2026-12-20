"""NPC pass 70 round 18: docs/NPC-TEXT-AUDIT.md saved with tables and full list."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass70_helpers as H

DOC = H.ROOT / "docs" / "NPC-TEXT-AUDIT.md"
class NpcPass70Round18(unittest.TestCase):
    def test_round18(self) -> None:
        self.assertTrue(DOC.exists(), "NPC text audit doc missing")
        text = DOC.read_text(encoding="utf-8")
        for needle in (
            "| **All lines collected** | **185** |",
            "## Problem class: Spelling",
            "## Problem class: Placeholder or debug word",
            "## Problem class: 320 px fit",
            "## Problem class: Name cap",
            "## Problem class: Timing and repeats on a phone",
            "## Fixes done in lane",
            "## Taste calls for Arslan",
            "## Every collected line",
            "TEXT-NPC-1", "TEXT-NPC-2", "TEXT-NPC-3", "TEXT-NPC-4",
            "TEST ONLY",
        ):
            self.assertIn(needle, text)
        rows = [line for line in text.splitlines() if line.startswith("| ") and line.split("|")[1].strip().isdigit()]
        self.assertGreaterEqual(len(rows), 185)

if __name__ == "__main__":
    unittest.main()
