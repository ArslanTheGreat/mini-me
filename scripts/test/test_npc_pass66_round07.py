import unittest
from npc_pass64_helpers import attrs_for, publish_rect
from npc_pass66_helpers import deepwell_prompt, deepwell_src, fit_four, pairwise_clear, travel_line


class NpcPass66Round07(unittest.TestCase):
    def test_target2_four_widgets_clear_at_360x640_and_prompt_between_banner_and_guide(self):
        self.assertIn("Pass 66 target 2", deepwell_src())
        w, h = 360, 640
        banner = publish_rect(w)
        travel = travel_line(w, h)
        well = deepwell_prompt(w, h)
        attrs = attrs_for(True, False, True, banner)
        fitted, gp, _, pub, tl, wp = fit_four(w, h, attrs, travel, well)
        self.assertIsNotNone(fitted)
        self.assertTrue(pairwise_clear(fitted, pub, tl, wp, gp))
        self.assertLess(banner[1] + banner[3], well[1])
        self.assertLess(well[1] + well[3], gp[1])


if __name__ == "__main__":
    unittest.main()
