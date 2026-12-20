import unittest
from npc_pass63_helpers import guidancehud, talkbox


class NpcPass63Round16(unittest.TestCase):
    def test_pass62_closing_one_does_not_change_the_other_after_revert(self):
        hud = guidancehud()
        box = talkbox()
        self.assertIn("local function clearHints() hintQueue = {}", hud)
        self.assertIn('gui:SetAttribute("HintBannerX", hb.x)', hud)
        self.assertNotIn("hintBanner.Visible", box)
        self.assertNotIn("hintQueue", box)
        self.assertIn("if not talkInputDown then restoreHeldForRelease() end", box)
        self.assertIn("Pass 63 target 1", box)
        self.assertNotIn("HudLayout.hintBanner", box)
        self.assertNotIn("HudLayout.hintBanner", hud)


if __name__ == "__main__":
    unittest.main()
