import unittest
from npc_pass60_helpers import people


class NpcPass60Round07(unittest.TestCase):
    def test_queue_compacts_dense_and_keeps_admit_needles(self):
        src = people()
        self.assertIn("if entry ~= nil then table.insert(active, entry) end", src)
        self.assertIn("facingTurnQueue = active facingTurnHead = 1", src)
        self.assertIn("if facingTurnHead > #facingTurnQueue then facingTurnQueue = {} facingTurnHead = 1 end facingTurnCompact()", src)
        self.assertIn("table.insert(facingTurnQueue, entry)", src)


if __name__ == "__main__":
    unittest.main()
