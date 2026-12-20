import unittest
from npc_pass64_helpers import guidancehud


class NpcPass64Round05(unittest.TestCase):
    def test_timer_hide_clears_then_show_next_publishes_drawn_rect(self):
        src = guidancehud()
        for needle in [
            "-- Pass 64 target 1: the banner is down until the next queued hint shows.",
            "hintBanner.Visible = false hintBusy = false -- Pass 64 target 1: the banner is down until the next queued hint shows. clearHintBanner() showNextHint()",
            "-- Pass 64 target 2: publish the shown banner's rect, never a queued hint's stale rect.",
            "hintBanner.Text = text hintBanner.Visible = true -- Pass 64 target 2: publish the shown banner's rect, never a queued hint's stale rect. publishHintBanner(hintBannerRect or bannerRectNow())",
        ]:
            self.assertIn(needle, src)


if __name__ == "__main__":
    unittest.main()
