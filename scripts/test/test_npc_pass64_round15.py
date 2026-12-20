import unittest
from npc_pass64_helpers import crosses, fit_live, publish_rect, talkbox


class NpcPass64Round15(unittest.TestCase):
    def test_talkbox_reads_live_rect_only_no_old_geometry_fallback(self):
        src = talkbox()
        for needle in [
            "local function publishedHintBanner()",
            'local guide = ph and ph:FindFirstChild("GuideHud")',
            'local active = guide and guide:GetAttribute("HintBannerActive")',
            'guide:GetAttribute("HintBannerX")',
            "if active == true and type(x) == \"number\"",
            "return nil end)",
            "local hintBanner = publishedHintBanner()",
            "local bannerHit = type(hintBanner) == \"table\" and HudLayout.crosses(r, hintBanner)",
        ]:
            self.assertIn(needle, src)
        self.assertNotIn("HudLayout.hintBanner", src)
        self.assertNotIn("HudLayout.guidePanel(vp).w", src)
        rect = publish_rect(320)
        fitted, _, _, pub = fit_live(320, 568, {"active": True, "x": rect[0], "y": rect[1], "w": rect[2], "h": rect[3]})
        self.assertEqual(pub, rect)
        self.assertFalse(crosses(fitted, rect))


if __name__ == "__main__":
    unittest.main()
