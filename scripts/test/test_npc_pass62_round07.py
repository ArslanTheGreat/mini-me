import unittest
from npc_pass62_helpers import talkbox


class NpcPass62Round07(unittest.TestCase):
    def test_fit_talk_box_avoids_hint_banner_and_keeps_old_pins(self):
        src = talkbox()
        for needle in [
            "-- Pass 62 target 2: the Guidance hint banner also owns its band.",
            "local okHintBanner, hintBanner = pcall(function() return HudLayout.hintBanner(vp) end)",
            "local bannerHit = okHintBanner and type(hintBanner) == \"table\" and HudLayout.crosses(r, hintBanner)",
            "clear = clear and not HudLayout.crosses(c, hintBanner)",
            "if not HudLayout.crosses(r, guide) then",
            "return HudLayout.topBar(vp), HudLayout.banner(vp), HudLayout.hint(vp)",
        ]:
            self.assertIn(needle, src)


if __name__ == "__main__":
    unittest.main()
