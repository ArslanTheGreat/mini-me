import unittest
from npc_pass62_helpers import PAIRS, guidancehud, hudlayout, read


class NpcPass62Round06(unittest.TestCase):
    def test_shared_hint_banner_rect_and_guidance_uses_it(self):
        layout = hudlayout()
        hud = guidancehud()
        for needle in [
            "-- Pass 62 target 2: the Guidance hint banner's on-screen rect.",
            "function HudLayout.hintBanner(vp)",
            "local w = math.min(420, math.max(240, guide.w - 24))",
            "return rect((vp.w - w) / 2, 64, w, 30)",
        ]:
            self.assertIn(needle, layout)
        for needle in [
            "local hintBannerRef = nil",
            "local hb = HudLayout.hintBanner(vp)",
            "hintBannerRef.Size = UDim2.fromOffset(hb.w, hb.h)",
            "hintBannerRef = hintBanner",
        ]:
            self.assertIn(needle, hud)
        self.assertEqual(read(PAIRS["HudLayout.luau"][0]), read(PAIRS["HudLayout.luau"][1]))
        self.assertEqual(read(PAIRS["GuidanceHud.luau"][0]), read(PAIRS["GuidanceHud.luau"][1]))


if __name__ == "__main__":
    unittest.main()
