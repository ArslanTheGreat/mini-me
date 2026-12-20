import unittest
from npc_pass64_helpers import attrs_for, guidancehud, published, publish_rect


class NpcPass64Round08(unittest.TestCase):
    def test_next_queued_hint_republishes_matching_drawn_rect(self):
        rect = publish_rect(390)
        # timer: first hides and clears, then showNextHint shows second and publishes again
        hidden = attrs_for(False, False, True, rect)
        self.assertIsNone(published(hidden))
        next_shown = attrs_for(True, False, True, rect)
        self.assertEqual(published(next_shown), rect)
        src = guidancehud()
        self.assertIn("clearHintBanner() showNextHint()", src)
        self.assertIn("publishHintBanner(hintBannerRect or bannerRectNow())", src)
        self.assertIn("hintBanner.Text = text hintBanner.Visible = true", src)


if __name__ == "__main__":
    unittest.main()
