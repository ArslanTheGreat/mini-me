import unittest
from npc_pass64_helpers import attrs_for, guidancehud, published, publish_rect


class NpcPass64Round02(unittest.TestCase):
    def test_publish_only_when_banner_is_actually_drawn(self):
        src = guidancehud()
        for needle in [
            "-- Pass 64 target 1: only a banner that is actually drawn publishes a live rect.",
            "if not hintBannerRef or not hintBannerRef.Visible or not gui.Enabled or guideHidden then",
            "clearHintBanner()",
            "return",
            'gui:SetAttribute("HintBannerActive", true)',
        ]:
            self.assertIn(needle, src)
        rect = publish_rect(320)
        self.assertEqual(attrs_for(True, False, True, rect)["active"], True)
        self.assertEqual(published(attrs_for(True, False, True, rect)), rect)
        for state in [(False, False, True), (True, True, True), (True, False, False)]:
            attrs = attrs_for(*state, rect)
            self.assertEqual((attrs["active"], attrs["x"], attrs["w"]), (False, 0, 0))
            self.assertIsNone(published(attrs))


if __name__ == "__main__":
    unittest.main()
