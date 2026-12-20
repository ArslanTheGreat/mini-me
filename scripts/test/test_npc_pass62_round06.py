import unittest
from npc_pass62_helpers import PAIRS, guidancehud, hudlayout, read


class NpcPass62Round06(unittest.TestCase):
    def test_hint_banner_rect_is_published_by_guidance_hud(self):
        layout = hudlayout()
        hud = guidancehud()
        for needle in [
            "HudLayout.hintBanner",
            "Pass 62 target 2",
        ]:
            self.assertNotIn(needle, layout)
        for needle in [
            "-- Pass 63 target 1: publish the banner rect on GuideHud for the talk box to read.",
            "local function publishHintBanner(hb)",
            'gui:SetAttribute("HintBannerX", hb.x)',
            "local hbw = math.min(420, math.max(240, width - 24))",
            "local hb = { x = (vp.w - hbw) / 2, y = 64, w = hbw, h = 30 }",
            "publishHintBanner(hb)",
            "hintBannerRef.Size = UDim2.fromOffset(hb.w, hb.h)",
            "hintBannerRef = hintBanner",
        ]:
            self.assertIn(needle, hud)
        self.assertEqual(read(PAIRS["HudLayout.luau"][0]), read(PAIRS["HudLayout.luau"][1]))
        self.assertEqual(read(PAIRS["GuidanceHud.luau"][0]), read(PAIRS["GuidanceHud.luau"][1]))


if __name__ == "__main__":
    unittest.main()
