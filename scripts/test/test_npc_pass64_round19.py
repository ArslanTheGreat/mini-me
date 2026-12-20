import unittest
from npc_pass64_helpers import (
    GUIDANCE_BETA, GUIDANCE_MAP, HUD_LAYOUT_BETA, HUD_LAYOUT_MAP,
    TALKBOX_BETA, TALKBOX_MAP, guidancehud, read, talkbox,
)


class NpcPass64Round19(unittest.TestCase):
    def test_hud_pairs_identical_and_pass63_contract_kept(self):
        for left, right in [
            (GUIDANCE_BETA, GUIDANCE_MAP),
            (TALKBOX_BETA, TALKBOX_MAP),
            (HUD_LAYOUT_BETA, HUD_LAYOUT_MAP),
        ]:
            self.assertEqual(read(left), read(right), left)
        hud = guidancehud()
        box = talkbox()
        self.assertIn("HintBannerActive", hud)
        self.assertIn("HintBannerActive", box)
        self.assertIn("publishHintBanner(hb)", hud)
        self.assertIn("clearHintBanner()", hud)
        self.assertIn("publishedHintBanner()", box)
        self.assertNotIn("HudLayout.hintBanner", hud)
        self.assertNotIn("HudLayout.hintBanner", box)
        for path in (HUD_LAYOUT_BETA, HUD_LAYOUT_MAP):
            self.assertNotIn("hintBanner", read(path), path)


if __name__ == "__main__":
    unittest.main()
