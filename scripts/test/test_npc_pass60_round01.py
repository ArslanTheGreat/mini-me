import unittest
from npc_pass60_helpers import PAIRS, people, read


class NpcPass60Round01(unittest.TestCase):
    def test_queue_helpers_and_map_copy(self):
        src = people()
        for needle in [
            "local function facingTurnCompact()",
            "local function facingTurnRemove(entry)",
            "local function facingTurnClear()",
            "local function facingTurnPrune(now: number)",
        ]:
            self.assertIn(needle, src)
        self.assertEqual(read(PAIRS["People.luau"][0]), read(PAIRS["People.luau"][1]))


if __name__ == "__main__":
    unittest.main()
