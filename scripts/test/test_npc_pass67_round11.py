import unittest
from npc_pass67_helpers import arbitration_model, deepwell_src


class NpcPass67Round11(unittest.TestCase):
    def test_target2_walk_away_shows_the_other_prompt_with_no_loss(self):
        src = deepwell_src()
        self.assertIn("Pass 67 target 2", src)
        # NPC wins first; walking away hides NPC and lets Deep Well show.
        step1 = arbitration_model(well_dist=8.0, npc_dist=4.0)
        step2 = arbitration_model(well_dist=8.0, npc_dist=4.0, npc_in_range=False, npc_shown=False)
        self.assertEqual(step1["shown"], 1)
        self.assertFalse(step1["well_visible"])
        self.assertTrue(step2["well_visible"])
        self.assertEqual(step2["shown"], 1)
        # Deep Well wins first; walking away restores the NPC prompt default style.
        step3 = arbitration_model(well_dist=4.0, npc_dist=8.0)
        step4 = arbitration_model(well_dist=4.0, npc_dist=8.0, selected_well=False)
        self.assertEqual(step3["shown"], 1)
        self.assertEqual(step3["npc_style"], "Custom")
        self.assertTrue(step4["npc_visible"])
        self.assertEqual(step4["npc_style"], "Default")
        self.assertEqual(step4["shown"], 1)


if __name__ == "__main__":
    unittest.main()
