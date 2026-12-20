"""NPC pass 69 round 08: NpcTalk Player mock UserId and second press clock step."""

import unittest
from npc_pass69_helpers import run_cases

CASES = [('test_npc_pass23_round10', 'NpcPass23Round10', 'test_second_press_close_pcall'), ('test_npc_pass4_round16', 'NpcPass4Round16', 'test_close_clears_last_line')]


class NpcPass69Round08(unittest.TestCase):
    def test_target_cases(self):
        result = run_cases(CASES)
        self.assertEqual(result["ran"], len(CASES))
        self.assertEqual(result["failures"], [])
        self.assertEqual(result["errors"], [])


if __name__ == "__main__":
    unittest.main()
