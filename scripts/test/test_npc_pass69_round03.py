"""NPC pass 69 round 03: People guard tests keep walker alive under pcall faults."""

import unittest
from npc_pass69_helpers import run_cases

CASES = [('test_npc_pass22_round09', 'NpcPass22Round09', 'test_heartbeat_player_position_pcall'), ('test_npc_pass22_round12', 'NpcPass22Round12', 'test_heartbeat_moveto_pcall'), ('test_npc_pass23_round15', 'NpcPass23Round15', 'test_idle_root_parent_pcall'), ('test_npc_pass23_round16', 'NpcPass23Round16', 'test_stuck_teleport_cframe_pcall'), ('test_npc_pass23_round17', 'NpcPass23Round17', 'test_heartbeat_character_pcall'), ('test_npc_pass9_round04', 'NpcPass9Round04', 'test_bad_player_root_skipped'), ('test_npc_pass9_round05', 'NpcPass9Round05', 'test_idle_missing_root')]


class NpcPass69Round03(unittest.TestCase):
    def test_target_cases(self):
        result = run_cases(CASES)
        self.assertEqual(result["ran"], len(CASES))
        self.assertEqual(result["failures"], [])
        self.assertEqual(result["errors"], [])


if __name__ == "__main__":
    unittest.main()
