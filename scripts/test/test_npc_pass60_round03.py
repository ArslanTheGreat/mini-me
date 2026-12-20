import unittest
from npc_pass60_helpers import people


class NpcPass60Round03(unittest.TestCase):
    def test_heartbeat_dead_model_drops_queue_and_keeps_old_cleanup(self):
        src = people()
        self.assertIn("-- Pass 60 target 1: drop its queued facing turn with the dead model.", src)
        self.assertIn("if dropFacingTurn then pcall(dropFacingTurn, entry) end", src)
        self.assertIn("if not walkerAlive(entry) then table.remove(tracked, index) end", src)


if __name__ == "__main__":
    unittest.main()
