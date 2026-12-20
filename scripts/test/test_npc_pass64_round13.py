import unittest
from npc_pass64_helpers import attrs_for, bottom_bar, crosses, fit_live, publish_rect, talkbox


class NpcPass64Round13(unittest.TestCase):
    def test_narrow_phone_two_row_bar_keeps_live_banner_clear(self):
        w, h = 320, 568
        bar, two_row = bottom_bar(w, h)
        self.assertTrue(two_row)
        rect = publish_rect(w)
        fitted, gp, two_row_live, pub = fit_live(w, h, attrs_for(True, False, True, rect))
        self.assertTrue(two_row_live)
        self.assertEqual(pub, rect)
        self.assertIsNotNone(fitted)
        self.assertFalse(crosses(fitted, rect))
        self.assertFalse(crosses(fitted, bar))
        self.assertFalse(crosses(fitted, gp))
        src = talkbox()
        for needle in [
            "-- Pass 64 target 3: read the live rect only and ignore it when GuidanceHud says no banner is up.",
            "local active = guide and guide:GetAttribute(\"HintBannerActive\")",
            "and w > 0 and h > 0 then",
        ]:
            self.assertIn(needle, src)


if __name__ == "__main__":
    unittest.main()
