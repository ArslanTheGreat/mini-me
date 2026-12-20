import unittest
from npc_pass64_helpers import guidancehud, publish_rect


class NpcPass64Round09(unittest.TestCase):
    def test_banner_rect_now_matches_layout_rect_on_all_sizes(self):
        src = guidancehud()
        for needle in [
            "-- Pass 64 target 2: the published rect always comes from the live banner layout.",
            "local function bannerRectNow()",
            "local camera = workspace.CurrentCamera",
            "local viewport = camera and camera.ViewportSize or Vector2.new(320, 568)",
            "local vp = HudLayout.viewport(viewport.X, viewport.Y)",
            "local width = HudLayout.guidePanel(vp).w",
            "local hbw = math.min(420, math.max(240, width - 24))",
            "return { x = (vp.w - hbw) / 2, y = 64, w = hbw, h = 30 }",
            "hintBannerRect = hb",
        ]:
            self.assertIn(needle, src)
        for w in (320, 360, 390, 1280):
            hb = publish_rect(w)
            self.assertEqual((hb[1], hb[3]), (64, 30))


if __name__ == "__main__":
    unittest.main()
