import unittest
from npc_pass63_helpers import crosses, fit_model, publish_rect, talkbox, guidancehud


class NpcPass63Round15(unittest.TestCase):
    def test_pass62_talk_box_and_banner_stay_clear_after_revert(self):
        for w in (320, 360, 390, 1280):
            banner = publish_rect(w)
            talk_w = min(340, w - 24)
            default = ((w - talk_w) / 2, 60, talk_w, 110)
            fitted = fit_model(w, 720, default, banner)
            self.assertIsNotNone(fitted)
            self.assertFalse(crosses(fitted, banner))
        box = talkbox()
        hud = guidancehud()
        self.assertIn("local hintBanner = publishedHintBanner()", box)
        self.assertIn("clear = clear and not HudLayout.crosses(c, hintBanner)", box)
        self.assertIn("publishHintBanner(hb)", hud)
        self.assertNotIn("HudLayout.hintBanner", box)
        self.assertNotIn("HudLayout.hintBanner", hud)


if __name__ == "__main__":
    unittest.main()
