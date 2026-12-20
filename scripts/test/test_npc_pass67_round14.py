import unittest
from npc_pass66_helpers import deepwell_prompt
from npc_pass67_helpers import deepwell_src, tap_model


class NpcPass67Round14(unittest.TestCase):
    def test_target3_hidden_screen_disabled_and_tap_near_reaches_camera(self):
        src = deepwell_src()
        for needle in [
            "promptGui.Enabled = false",
            "wellPromptButton.Visible = false promptGui.Enabled = false",
            "wellPromptButton.Visible = true promptGui.Enabled = true",
        ]:
            self.assertIn(needle, src)
        button = deepwell_prompt(320, 568)
        # Tap inside button is consumed; empty screen points near it reach the camera.
        inside = tap_model(320, 568, button[0] + 10, button[1] + 10, True)
        self.assertTrue(inside["button_hit"])
        self.assertFalse(inside["reaches_camera"])
        right = tap_model(320, 568, 318, 130, True)
        below = tap_model(320, 568, 160, 160, True)
        self.assertFalse(right["button_hit"])
        self.assertTrue(right["reaches_camera"])
        self.assertFalse(below["button_hit"])
        self.assertTrue(below["reaches_camera"])
        hidden = tap_model(320, 568, button[0] + 10, button[1] + 10, False)
        self.assertFalse(hidden["button_hit"])
        self.assertTrue(hidden["reaches_camera"])


if __name__ == "__main__":
    unittest.main()
