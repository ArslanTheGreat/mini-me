import unittest
from npc_pass62_helpers import guidancehud, talkbox


class NpcPass62Round09(unittest.TestCase):
    def test_closing_one_leaves_the_other_correct(self):
        hud = guidancehud()
        box = talkbox()
        # hint clear hides only the banner; talk hide never toggles HintBanner or hint queue
        self.assertIn("local function clearHints() hintQueue = {}", hud)
        self.assertIn("hintBanner.Visible = false", hud)
        self.assertIn("hintBanner.Visible = true", hud)
        self.assertNotIn('hintBanner.Name = "HintBanner"', box)
        self.assertNotIn("hintBanner.Visible", box)
        self.assertNotIn("hintQueue", box)
        self.assertIn("if not talkInputDown then restoreHeldForRelease() end", box)


if __name__ == "__main__":
    unittest.main()
