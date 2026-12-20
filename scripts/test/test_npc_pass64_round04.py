import unittest
from npc_pass64_helpers import guidancehud


class NpcPass64Round04(unittest.TestCase):
    def test_clear_hints_clears_published_rect(self):
        src = guidancehud()
        self.assertIn("local function clearHints() hintQueue = {} hintSerial += 1 hintBusy = false hintBanner.Text = \"\" hintBanner.Visible = false", src)
        self.assertIn("-- Pass 64 target 1: no banner is up, so the published rect is cleared.", src)
        self.assertIn("hintBanner.Visible = false -- Pass 64 target 1: no banner is up, so the published rect is cleared. clearHintBanner()", src)
        self.assertIn("gui:SetAttribute(\"HintBannerActive\", false)", src)


if __name__ == "__main__":
    unittest.main()
