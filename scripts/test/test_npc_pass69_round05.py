"""NPC pass 69 round 05: People idle, walk, blink, sway and scan keep C0 axes."""

import unittest
from npc_pass69_helpers import run_cases

CASES = [('test_npc_pass4_round02', 'NpcPass4Round02', 'test_idle_blink'), ('test_npc_pass4_round03', 'NpcPass4Round03', 'test_idle_weight_shift'), ('test_npc_pass4_round04', 'NpcPass4Round04', 'test_ambient_idle_look'), ('test_npc_pass4_round05', 'NpcPass4Round05', 'test_walk_head_bob'), ('test_npc_pass4_round07', 'NpcPass4Round07', 'test_waypoint_rest'), ('test_npc_pass4_round13', 'NpcPass4Round13', 'test_stander_turn_level_gate'), ('test_npc_pass4_round15', 'NpcPass4Round15', 'test_walk_blink'), ('test_npc_pass5_round06', 'NpcPass5Round06', 'test_double_blink'), ('test_npc_pass5_round07', 'NpcPass5Round07', 'test_idle_attentive_still'), ('test_npc_pass5_round08', 'NpcPass5Round08', 'test_walk_bob_speed'), ('test_npc_pass5_round09', 'NpcPass5Round09', 'test_area_scan_range'), ('test_npc_pass5_round10', 'NpcPass5Round10', 'test_walk_shoulder_roll')]


class NpcPass69Round05(unittest.TestCase):
    def test_target_cases(self):
        result = run_cases(CASES)
        self.assertEqual(result["ran"], len(CASES))
        self.assertEqual(result["failures"], [])
        self.assertEqual(result["errors"], [])


if __name__ == "__main__":
    unittest.main()
