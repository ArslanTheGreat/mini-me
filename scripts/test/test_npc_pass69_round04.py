"""NPC pass 69 round 04: People pause, stride and waypoint gates run with C0 joints."""

import unittest
from npc_pass69_helpers import run_cases

CASES = [('test_npc_pass2_round03', 'NpcPass2Round03', 'test_idle_head_yaw_axis_and_offset'), ('test_npc_pass2_round04', 'NpcPass2Round04', 'test_walk_gait_pitch_axis'), ('test_npc_pass2_round05', 'NpcPass2Round05', 'test_walker_pauses_for_nearby_player'), ('test_npc_pass3_round05', 'NpcPass3Round05', 'test_resume_after_pause'), ('test_npc_pass3_round06', 'NpcPass3Round06', 'test_vertical_pause_gate'), ('test_npc_pass3_round07', 'NpcPass3Round07', 'test_stride_scales_with_speed'), ('test_npc_pass3_round08', 'NpcPass3Round08', 'test_waypoint_radius')]


class NpcPass69Round04(unittest.TestCase):
    def test_target_cases(self):
        result = run_cases(CASES)
        self.assertEqual(result["ran"], len(CASES))
        self.assertEqual(result["failures"], [])
        self.assertEqual(result["errors"], [])


if __name__ == "__main__":
    unittest.main()
