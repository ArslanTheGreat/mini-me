"""NPC pass 69 round 09: NpcTalk hold and start state with realistic Player mock."""

import unittest
from npc_pass69_helpers import run_cases

CASES = [('test_npc_pass7_round11', 'NpcPass7Round11', 'test_start_keeps_state'), ('test_npc_pass7_round13', 'NpcPass7Round13', 'test_talk_hold_attr')]


class NpcPass69Round09(unittest.TestCase):
    def test_target_cases(self):
        result = run_cases(CASES)
        self.assertEqual(result["ran"], len(CASES))
        self.assertEqual(result["failures"], [])
        self.assertEqual(result["errors"], [])


if __name__ == "__main__":
    unittest.main()
