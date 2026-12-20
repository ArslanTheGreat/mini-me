import unittest
from npc_pass64_helpers import attrs_for, guidancehud, published, publish_rect


class NpcPass64Round10(unittest.TestCase):
    def test_guide_hidden_then_restored_republishes_live_rect(self):
        rect = publish_rect(320)
        hidden = attrs_for(True, True, True, rect)
        self.assertIsNone(published(hidden))
        restored = attrs_for(True, False, True, rect)
        self.assertEqual(published(restored), rect)
        src = guidancehud()
        for needle in [
            "guideHidden = hideGuide",
            "local bannerVisible = hintBusy and not hideGuide and gui.Enabled",
            "if bannerVisible then publishHintBanner(hintBannerRect or bannerRectNow()) else clearHintBanner() end",
            "-- Pass 64 target 1: when the guide is hidden, the banner is down and its rect is cleared.",
        ]:
            self.assertIn(needle, src)


if __name__ == "__main__":
    unittest.main()
