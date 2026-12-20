"""NPC pass 70 round 06: Guidance queue skips a hint already queued or showing."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass70_helpers as H

class NpcPass70Round06(unittest.TestCase):
    def test_round06(self) -> None:
        src = H.same_copy("Guidance")
        block = src[src.index("local function queueHint"):src.index("local function dropHintQueue")]
        self.assertIn("for _, queued in ipairs(queue)", block)
        self.assertIn("if queued == text then", block)
        result = H.run_guidance_queue(["A", "B", "B"])
        self.assertEqual(result["events"], ["A", "B"])
        self.assertEqual(result["queued"], ["B"])
        result2 = H.run_guidance_queue(["A", "A", "B"])
        self.assertEqual(result2["events"], ["A", "B"])

if __name__ == "__main__":
    unittest.main()
