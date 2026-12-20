import unittest
from npc_pass67_helpers import arbitration_model, deepwell_src


class NpcPass67Round10(unittest.TestCase):
    def test_target2_deepwell_nearer_wins_and_suppresses_other_style(self):
        src = deepwell_src()
        for needle in [
            "local function suppressOtherPrompt(prompt)",
            "prompt.Style = Enum.ProximityPromptStyle.Custom",
            "local function restoreOtherStyle(prompt)",
            "prompt.Style = original",
        ]:
            self.assertIn(needle, src)
        result = arbitration_model(well_dist=4.0, npc_dist=8.0)
        self.assertTrue(result["well_visible"])
        self.assertFalse(result["npc_visible"])
        self.assertEqual(result["npc_style"], "Custom")
        self.assertEqual(result["shown"], 1)


if __name__ == "__main__":
    unittest.main()
