import unittest
from npc_pass67_helpers import cards_button_rect, deepwell_src, plan_rects_320, tap_model
from npc_pass66_helpers import deepwell_prompt
from npc_pass63_helpers import crosses


class NpcPass67Round15(unittest.TestCase):
    def test_target3_no_cards_button_overlap_and_no_fullscreen_catcher(self):
        src = deepwell_src()
        self.assertIn("Pass 67 target 3", src)
        # No pool of full-screen input blockers around the prompt button.
        for bad in ["wellPromptButton.Size = UDim2.fromScale(1, 1)", "wellPromptButton.AnchorPoint = Vector2.new(0, 0) wellPromptButton.Size = UDim2.fromScale"]:
            self.assertNotIn(bad, src)
        self.assertIn("wellPromptButton.Active = true", src)
        button = deepwell_prompt(320, 568)
        plan = plan_rects_320()
        # Bottom row has BAG, GEMS, PARTY, RIDE, SHOP, SET; no play-view CARDS button remains.
        self.assertEqual(len(plan["buttons"]), 6)
        self.assertFalse(crosses(button, cards_button_rect()))
        self.assertFalse(crosses(button, plan["stick"]))
        self.assertFalse(crosses(button, plan["jump"]))
        for x, y in [(310, 120), (20, 160), (160, 158)]:
            result = tap_model(320, 568, x, y, button is not None)
            self.assertTrue(result["reaches_camera"], (x, y))


if __name__ == "__main__":
    unittest.main()
