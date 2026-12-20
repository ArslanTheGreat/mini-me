import unittest
from npc_pass63_helpers import guidancehud, talkbox


class NpcPass63Round07(unittest.TestCase):
    def test_closing_one_leaves_the_other_correct(self):
        hud = guidancehud()
        box = talkbox()
        self.assertIn("local function clearHints() hintQueue = {}", hud)
        self.assertIn("hintBanner.Visible = false", hud)
        self.assertIn("hintBanner.Visible = true", hud)
        self.assertIn('gui:SetAttribute("HintBannerX", hb.x)', hud)
        self.assertNotIn('hintBanner.Name = "HintBanner"', box)
        self.assertNotIn("hintBanner.Visible", box)
        self.assertNotIn("hintQueue", box)
        self.assertNotIn('SetAttribute("HintBannerX", nil)', hud)
        self.assertNotIn("HudLayout.hintBanner", box)
        self.assertNotIn("HudLayout.hintBanner", hud)


if __name__ == "__main__":
    unittest.main()
