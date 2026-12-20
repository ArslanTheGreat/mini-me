import unittest
from npc_pass65_helpers import (
    attrs_for, fit_live_travel, pairwise_clear, publish_rect, published, talkbox, travel_line,
)


class NpcPass65Round05(unittest.TestCase):
    def test_three_items_clear_at_320_with_live_banner_rect(self):
        banner = publish_rect(320)
        attrs = attrs_for(True, False, True, banner)
        self.assertEqual(published(attrs), banner)
        travel = travel_line(320, 568)
        fitted, gp, two_row, pub, tl = fit_live_travel(320, 568, attrs, travel)
        self.assertTrue(two_row)
        self.assertIsNotNone(fitted)
        self.assertTrue(pairwise_clear(fitted, pub, tl))
        self.assertTrue(pairwise_clear(pub, tl))
        src = talkbox()
        self.assertIn("local function publishedHintBanner()", src)
        self.assertIn("local function liveTravelLine()", src)
        self.assertIn("local travelLine = liveTravelLine()", src)


if __name__ == "__main__":
    unittest.main()
