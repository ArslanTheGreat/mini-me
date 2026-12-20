import unittest
from npc_pass64_helpers import attrs_for, crosses, fit_live, publish_rect, talkbox


class NpcPass64Round12(unittest.TestCase):
    def test_talkbox_clear_of_live_banner_at_phone_and_desktop_sizes(self):
        for w, h in [(320, 568), (360, 640), (390, 844), (1280, 720)]:
            rect = publish_rect(w)
            attrs = attrs_for(True, False, True, rect)
            fitted, gp, two_row, pub = fit_live(w, h, attrs)
            self.assertIsNotNone(fitted, (w, h))
            self.assertEqual(pub, rect)
            self.assertFalse(crosses(fitted, rect), (w, h, fitted, rect))
            self.assertFalse(crosses(fitted, gp), (w, h, fitted, gp))
        self.assertTrue(fit_live(320, 568, attrs_for(True, False, True, publish_rect(320)))[2])
        self.assertTrue(fit_live(360, 640, attrs_for(True, False, True, publish_rect(360)))[2])
        self.assertFalse(fit_live(390, 844, attrs_for(True, False, True, publish_rect(390)))[2])
        src = talkbox()
        self.assertIn("-- Pass 64 target 3: read the live rect only and ignore it when GuidanceHud says no banner is up.", src)
        self.assertIn("local hintBanner = publishedHintBanner()", src)
        self.assertNotIn("HudLayout.hintBanner", src)


if __name__ == "__main__":
    unittest.main()
