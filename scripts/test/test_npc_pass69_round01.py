"""NPC pass 69 round 01: Target 1 all 51 differing tests now pass with real Luau."""

import unittest
from npc_pass69_helpers import run_all_51, DIFF_51


class NpcPass69Round01(unittest.TestCase):
    def test_target_all_51(self):
        self.assertEqual(len(DIFF_51), 51)
        result = run_all_51()
        self.assertEqual(result["ran"], 51)
        self.assertEqual(result["failures"], [])
        self.assertEqual(result["errors"], [])


if __name__ == "__main__":
    unittest.main()
