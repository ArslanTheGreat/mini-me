import unittest
from npc_pass63_helpers import guidancehud


class NpcPass63Round03(unittest.TestCase):
    def test_guidance_hud_publishes_its_own_banner_rect(self):
        src = guidancehud()
        for needle in [
            "-- Pass 63 target 1: publish the banner rect on GuideHud for the talk box to read.",
            "local function publishHintBanner(hb)",
            'gui:SetAttribute("HintBannerX", hb.x)',
            'gui:SetAttribute("HintBannerY", hb.y)',
            'gui:SetAttribute("HintBannerW", hb.w)',
            'gui:SetAttribute("HintBannerH", hb.h)',
            "local hbw = math.min(420, math.max(240, width - 24))",
            "local hb = { x = (vp.w - hbw) / 2, y = 64, w = hbw, h = 30 }",
            "publishHintBanner(hb)",
            "hintBannerRef.Size = UDim2.fromOffset(hb.w, hb.h)",
            "hintBannerRef.Position = UDim2.fromOffset(hb.x + hb.w / 2, hb.y)",
        ]:
            self.assertIn(needle, src)
        self.assertNotIn("HudLayout.hintBanner", src)


if __name__ == "__main__":
    unittest.main()
