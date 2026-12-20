import unittest
from npc_pass64_helpers import guidancehud


class NpcPass64Round01(unittest.TestCase):
    def test_clear_hint_banner_marks_inactive_and_zeroes_rect(self):
        src = guidancehud()
        for needle in [
            "-- Pass 64 target 1: clear the published rect when no banner is on screen.",
            "local function clearHintBanner()",
            'gui:SetAttribute("HintBannerActive", false)',
            'gui:SetAttribute("HintBannerX", 0)',
            'gui:SetAttribute("HintBannerY", 0)',
            'gui:SetAttribute("HintBannerW", 0)',
            'gui:SetAttribute("HintBannerH", 0)',
            "clearHintBanner()",
        ]:
            self.assertIn(needle, src)


if __name__ == "__main__":
    unittest.main()
