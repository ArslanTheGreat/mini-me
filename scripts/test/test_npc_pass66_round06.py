import unittest
from npc_pass64_helpers import attrs_for, publish_rect
from npc_pass66_helpers import deepwell_prompt, fit_four, inside_view, pairwise_clear, talkbox, travel_line


class NpcPass66Round06(unittest.TestCase):
    def test_target2_four_widgets_clear_at_320x568(self):
        src = talkbox()
        self.assertIn("Pass 66 target 2", src)
        w, h = 320, 568
        banner = publish_rect(w)
        travel = travel_line(w, h)
        well = deepwell_prompt(w, h)
        attrs = attrs_for(True, False, True, banner)
        fitted, gp, _, pub, tl, wp = fit_four(w, h, attrs, travel, well)
        self.assertIsNotNone(fitted)
        self.assertTrue(pairwise_clear(fitted, pub, tl, wp, gp))
        self.assertTrue(inside_view(w, h, fitted, 12))
        self.assertTrue(pairwise_clear(pub, tl, wp))


if __name__ == "__main__":
    unittest.main()
