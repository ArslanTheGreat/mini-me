"""NPC pass 69 round 16: All 51 failures pass in one run."""

import unittest
from npc_pass69_helpers import run_all_51, DIFF_51


class NpcPass69Round16(unittest.TestCase):
    def test_target_all_51(self):
        self.assertEqual(len(DIFF_51), 51)
        result = run_all_51()
        self.assertEqual(result["ran"], 51)
        self.assertEqual(result["failures"], [])
        self.assertEqual(result["errors"], [])


if __name__ == "__main__":
    unittest.main()
