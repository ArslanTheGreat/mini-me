"""NPC pass 69 round 14: All 44 People failures pass with real Luau."""

import unittest
from npc_pass69_helpers import run_cases, PEOPLE_44


class NpcPass69Round14(unittest.TestCase):
    def test_people_44(self):
        self.assertEqual(len(PEOPLE_44), 44)
        result = run_cases(PEOPLE_44)
        self.assertEqual(result["ran"], 44)
        self.assertEqual(result["failures"], [])
        self.assertEqual(result["errors"], [])


if __name__ == "__main__":
    unittest.main()
