"""NPC pass 69 round 15: All 6 NpcTalk failures pass with real Luau."""

import unittest
from npc_pass69_helpers import run_cases, NPCTALK_6


class NpcPass69Round15(unittest.TestCase):
    def test_npctalk_6(self):
        self.assertEqual(len(NPCTALK_6), 6)
        result = run_cases(NPCTALK_6)
        self.assertEqual(result["ran"], 6)
        self.assertEqual(result["failures"], [])
        self.assertEqual(result["errors"], [])


if __name__ == "__main__":
    unittest.main()
