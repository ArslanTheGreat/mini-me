import unittest
from npc_pass65_helpers import (
    attrs_for, fit_live_travel, pairwise_clear, publish_rect, published, talkbox, travel_line,
)


class NpcPass65Round06(unittest.TestCase):
    def test_three_items_clear_at_360_and_banner_read_live(self):
        banner = publish_rect(360)
        attrs = attrs_for(True, False, True, banner)
        self.assertEqual(published(attrs), banner)
        self.assertIsNone(published(attrs_for(False, True, True, banner)))
        travel = travel_line(360, 640)
        fitted, gp, two_row, pub, tl = fit_live_travel(360, 640, attrs, travel)
        self.assertIsNotNone(fitted)
        self.assertTrue(pairwise_clear(fitted, pub, tl))
        src = talkbox()
        for needle in [
            'local active = guide and guide:GetAttribute("HintBannerActive")',
            "local hintBanner = publishedHintBanner()",
            "local function liveTravelLine()",
            "local travelHit = type(travelLine) == \"table\" and HudLayout.crosses(r, travelLine)",
        ]:
            self.assertIn(needle, src)


if __name__ == "__main__":
    unittest.main()
