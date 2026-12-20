import unittest
from npc_pass63_helpers import crosses, fit_model, guidancehud, publish_rect, talkbox


class NpcPass63Round06(unittest.TestCase):
    def test_published_banner_rect_and_fit_stay_clear_on_phone_and_desktop(self):
        for w in (240, 320, 360, 390, 1280):
            bx, by, bw, bh = publish_rect(w)
            self.assertEqual((by, bh), (64, 30))
            self.assertAlmostEqual(bx + bw / 2, w / 2, places=3)
            banner = (bx, by, bw, bh)
            talk_w = min(340, w - 24)
            default = ((w - talk_w) / 2, 60, talk_w, 110)
            fitted = fit_model(w, 720, default, banner)
            self.assertIsNotNone(fitted, (w, default, banner))
            self.assertFalse(crosses(fitted, banner), (w, fitted, banner))
        self.assertIn("publishHintBanner(hb)", guidancehud())
        self.assertIn("publishedHintBanner()", talkbox())
        self.assertNotIn("HudLayout.hintBanner", talkbox())
        self.assertNotIn("HudLayout.hintBanner", guidancehud())


if __name__ == "__main__":
    unittest.main()
