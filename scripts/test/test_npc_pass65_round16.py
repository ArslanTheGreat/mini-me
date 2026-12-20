import unittest
from npc_pass65_helpers import attrs_for, guidancehud, published, publish_rect


class NpcPass65Round16(unittest.TestCase):
    def test_card_page_hides_guide_and_published_banner_is_inactive(self):
        src = guidancehud()
        for needle in [
            "-- Pass 65 target 3: the card page overlay also hides the guide and holds hint banners.",
            "if cardPageOpen() then hideGuide = true end",
            "guideHidden = hideGuide",
            "local bannerVisible = hintBusy and not hideGuide and gui.Enabled",
        ]:
            self.assertIn(needle, src)
        rect = publish_rect(320)
        self.assertIsNone(published(attrs_for(True, True, True, rect)))
        self.assertEqual(published(attrs_for(True, False, True, rect)), rect)


if __name__ == "__main__":
    unittest.main()
