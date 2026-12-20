import unittest
from npc_pass64_helpers import attrs_for, guidancehud, published, publish_rect


class NpcPass64Round11(unittest.TestCase):
    def test_disabled_guide_gui_clears_and_reenable_republishes(self):
        rect = publish_rect(360)
        self.assertIsNone(published(attrs_for(True, False, False, rect)))
        self.assertEqual(published(attrs_for(True, False, True, rect)), rect)
        src = guidancehud()
        for needle in [
            "local bannerVisible = hintBusy and not hideGuide and gui.Enabled",
            "if not hintBannerRef or not hintBannerRef.Visible or not gui.Enabled or guideHidden then",
            "clearHintBanner() return end",
        ]:
            self.assertIn(needle, src)


if __name__ == "__main__":
    unittest.main()
