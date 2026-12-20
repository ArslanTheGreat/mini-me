"""NPC pass 69 round 02: People mock IsDescendantOf keeps stander and walker alive."""

import unittest
from npc_pass69_helpers import run_cases

CASES = [('test_npc_pass1', 'NpcPass1Headless', 'test_people_build_stand_idle_and_walk_in_luau'), ('test_npc_pass1_round10', 'NpcPass1Round10', 'test_people_idle_is_c0_only'), ('test_npc_pass1_round11', 'NpcPass1Round11', 'test_walker_guards_and_c0_gait')]


class NpcPass69Round02(unittest.TestCase):
    def test_target_cases(self):
        result = run_cases(CASES)
        self.assertEqual(result["ran"], len(CASES))
        self.assertEqual(result["failures"], [])
        self.assertEqual(result["errors"], [])


if __name__ == "__main__":
    unittest.main()
