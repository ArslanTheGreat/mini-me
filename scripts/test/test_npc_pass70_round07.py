"""NPC pass 70 round 07: Quest already active toast fires once per step, not every press."""
from __future__ import annotations
import unittest
from scripts.test import npc_pass70_helpers as H

class NpcPass70Round07(unittest.TestCase):
    def test_round07(self) -> None:
        src = H.same_copy("Guidance")
        accept = src[src.index("function Guidance.accept"):src.index("function Guidance.seamBroke")]
        self.assertIn("acceptNudge[player] ~= step.key", accept)
        self.assertIn("acceptNudge[player] = step.key", accept)
        self.assertIn("acceptNudge[player] = nil", accept)
        self.assertIn("local acceptNudge = {}", src)
        tail = src[src.index("Players.PlayerRemoving:Connect"):]
        self.assertIn("acceptNudge[player] = nil", tail)

if __name__ == "__main__":
    unittest.main()
