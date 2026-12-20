"""NPC pass 69 round 10: NpcTalk leaving and switch speaker clear old holds."""

import unittest
from npc_pass69_helpers import run_cases

CASES = [('test_npc_pass8_round08', 'NpcPass8Round08', 'test_player_leaving_clears'), ('test_npc_pass8_round09', 'NpcPass8Round09', 'test_switch_speaker_clears_old')]


class NpcPass69Round10(unittest.TestCase):
    def test_target_cases(self):
        result = run_cases(CASES)
        self.assertEqual(result["ran"], len(CASES))
        self.assertEqual(result["failures"], [])
        self.assertEqual(result["errors"], [])


if __name__ == "__main__":
    unittest.main()
