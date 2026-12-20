import unittest
from npc_pass64_helpers import guidancehud


class NpcPass64Round03(unittest.TestCase):
    def test_hidden_guide_hides_banner_and_updates_attributes(self):
        src = guidancehud()
        for needle in [
            "-- Pass 64 target 1: when the guide is hidden, the banner is down and its rect is cleared.",
            "guideHidden = hideGuide",
            "local bannerVisible = hintBusy and not hideGuide and gui.Enabled",
            "if hintBannerRef and hintBannerRef.Visible ~= bannerVisible then",
            "hintBannerRef.Visible = bannerVisible",
            "if bannerVisible then publishHintBanner(hintBannerRect or bannerRectNow()) else clearHintBanner() end",
        ]:
            self.assertIn(needle, src)


if __name__ == "__main__":
    unittest.main()
