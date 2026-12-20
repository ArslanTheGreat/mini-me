"""NPC pass 69 round 07: People hold, rest and equal-name walker tests pass."""

import unittest
from npc_pass69_helpers import run_cases

CASES = [('test_npc_pass7_round14', 'NpcPass7Round14', 'test_people_honours_hold'), ('test_npc_pass8_round04', 'NpcPass8Round04', 'test_waypoint_resets_nudges'), ('test_npc_pass8_round05', 'NpcPass8Round05', 'test_rest_turns_to_player'), ('test_npc_pass8_round06', 'NpcPass8Round06', 'test_nonfinite_hold'), ('test_npc_pass8_round07', 'NpcPass8Round07', 'test_equal_name_walkers')]


class NpcPass69Round07(unittest.TestCase):
    def test_target_cases(self):
        result = run_cases(CASES)
        self.assertEqual(result["ran"], len(CASES))
        self.assertEqual(result["failures"], [])
        self.assertEqual(result["errors"], [])


if __name__ == "__main__":
    unittest.main()
