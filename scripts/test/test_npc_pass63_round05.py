import unittest
from npc_pass63_helpers import talkbox


class NpcPass63Round05(unittest.TestCase):
    def test_fit_talk_box_avoids_published_banner_and_keeps_old_pins(self):
        src = talkbox()
        for needle in [
            "-- Pass 63 target 1: the Guidance hint banner rect is published by GuidanceHud.",
            "local bannerHit = type(hintBanner) == \"table\" and HudLayout.crosses(r, hintBanner)",
            "if not HudLayout.crosses(r, guide) then if not bannerHit then return r end end",
            "-- Pass 63 target 1: also try clear bands under and above the published hint banner.",
            "table.insert(candidates, { x = r.x, y = hintBanner.y + hintBanner.h + HudLayout.TALK_GAP, w = r.w, h = r.h })",
            "table.insert(candidates, { x = r.x, y = hintBanner.y - HudLayout.TALK_GAP - r.h, w = r.w, h = r.h })",
            "clear = clear and not HudLayout.crosses(c, hintBanner)",
            "return HudLayout.topBar(vp), HudLayout.banner(vp), HudLayout.hint(vp)",
        ]:
            self.assertIn(needle, src)
        self.assertNotIn("HudLayout.hintBanner", src)


if __name__ == "__main__":
    unittest.main()
