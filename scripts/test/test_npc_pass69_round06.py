"""NPC pass 69 round 06: People role, speed, separation and nudge behaviour runs."""

import unittest
from npc_pass69_helpers import run_cases

CASES = [('test_npc_pass6_round04', 'NpcPass6Round04', 'test_breath_role'), ('test_npc_pass6_round05', 'NpcPass6Round05', 'test_paused_stride_still'), ('test_npc_pass6_round06', 'NpcPass6Round06', 'test_walk_root_roll'), ('test_npc_pass6_round07', 'NpcPass6Round07', 'test_shoulder_speed'), ('test_npc_pass6_round08', 'NpcPass6Round08', 'test_sway_area'), ('test_npc_pass6_round10', 'NpcPass6Round10', 'test_stuck_dt'), ('test_npc_pass7_round04', 'NpcPass7Round04', 'test_attentive_breath'), ('test_npc_pass7_round05', 'NpcPass7Round05', 'test_paused_looks_at_player'), ('test_npc_pass7_round06', 'NpcPass7Round06', 'test_walker_separation'), ('test_npc_pass7_round07', 'NpcPass7Round07', 'test_nudge_reset')]


class NpcPass69Round06(unittest.TestCase):
    def test_target_cases(self):
        result = run_cases(CASES)
        self.assertEqual(result["ran"], len(CASES))
        self.assertEqual(result["failures"], [])
        self.assertEqual(result["errors"], [])


if __name__ == "__main__":
    unittest.main()
