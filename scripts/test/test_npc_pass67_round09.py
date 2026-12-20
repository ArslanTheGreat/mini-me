import unittest
from npc_pass67_helpers import arbitration_model, deepwell_src


class NpcPass67Round09(unittest.TestCase):
    def test_target2_npc_nearer_wins_exactly_one_and_no_stack(self):
        self.assertIn("Pass 67 target 2", deepwell_src())
        result = arbitration_model(well_dist=8.0, npc_dist=4.0)
        self.assertFalse(result["well_visible"])
        self.assertTrue(result["npc_visible"])
        self.assertEqual(result["npc_style"], "Default")
        self.assertEqual(result["shown"], 1)


if __name__ == "__main__":
    unittest.main()
