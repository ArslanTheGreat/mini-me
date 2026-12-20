import unittest
from npc_pass66_helpers import deepwell_prompt
from npc_pass67_helpers import cards_button_rect, deepwell_src, plan_rects_320
from npc_pass63_helpers import crosses


class NpcPass67Round13(unittest.TestCase):
    def test_target3_touch_size_and_place_clear_of_controls_on_phone(self):
        src = deepwell_src()
        for needle in [
            "Pass 67 target 3: keep the prompt button input inside its 44 px plate only.",
            "wellPromptButton.Active = true",
            "wellPromptButton.Size = UDim2.fromOffset(width, 44)",
            "promptGui.Enabled = false",
        ]:
            self.assertIn(needle, src)
        button = deepwell_prompt(320, 568)
        self.assertEqual(button[3], 44)
        self.assertGreaterEqual(min(button[2], button[3]), 44)
        plan = plan_rects_320()
        self.assertFalse(crosses(button, plan["stick"]))
        self.assertFalse(crosses(button, plan["jump"]))
        self.assertFalse(crosses(button, plan["bar"]))
        for rect in plan["buttons"]:
            self.assertFalse(crosses(button, rect))
        self.assertFalse(crosses(button, cards_button_rect()))


if __name__ == "__main__":
    unittest.main()
