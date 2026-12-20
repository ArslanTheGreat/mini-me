import unittest
from npc_pass63_helpers import talkbox


class NpcPass63Round04(unittest.TestCase):
    def test_talkbox_reads_guidance_hud_published_rect(self):
        src = talkbox()
        for needle in [
            "-- Pass 63 target 1: read the banner rect GuidanceHud publishes on its own GUI.",
            "local function publishedHintBanner()",
            'local guide = ph and ph:FindFirstChild("GuideHud")',
            'guide:GetAttribute("HintBannerX")',
            'guide:GetAttribute("HintBannerY")',
            'guide:GetAttribute("HintBannerW")',
            'guide:GetAttribute("HintBannerH")',
            "return { x = x, y = y, w = w, h = h }",
            "local hintBanner = publishedHintBanner()",
        ]:
            self.assertIn(needle, src)
        self.assertNotIn("HudLayout.hintBanner", src)


if __name__ == "__main__":
    unittest.main()
