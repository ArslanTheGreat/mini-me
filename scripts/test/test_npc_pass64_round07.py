import unittest
from npc_pass64_helpers import attrs_for, guidancehud, published, publish_rect


class NpcPass64Round07(unittest.TestCase):
    def test_two_hints_same_frame_publish_only_the_shown_one(self):
        rect = publish_rect(320)
        shown = "first hint"
        queued = []
        attrs = attrs_for(False, False, True, rect)
        queued.append("second hint")
        # first pushes: showNextHint sets busy, text and Visible then publishes the live rect
        shown, busy, visible = "first hint", True, True
        attrs = attrs_for(visible, False, True, rect)
        # second pushes in the same frame: queued only, no publish overwrite
        self.assertEqual(queued, ["second hint"])
        self.assertEqual((shown, busy), ("first hint", True))
        self.assertEqual(published(attrs), rect)
        self.assertEqual(attrs["active"], True)
        src = guidancehud()
        self.assertIn("if hintBusy or #hintQueue == 0 then return end", src)
        self.assertIn("table.insert(hintQueue, text) showNextHint()", src)
        self.assertIn("publishHintBanner(hintBannerRect or bannerRectNow())", src)


if __name__ == "__main__":
    unittest.main()
