import unittest
from npc_pass66_helpers import live_rect, talkbox


class NpcPass66Round01(unittest.TestCase):
    def test_target1_travel_line_rect_only_counts_when_visible_and_nonempty(self):
        src = talkbox()
        for needle in [
            "Pass 66 target 1: an empty travel line is not visible and reserves no space.",
            "local text = label.Text",
            'if type(text) ~= "string" or string.match(text, "%S") == nil then return nil end',
        ]:
            self.assertIn(needle, src)
        self.assertIsNone(live_rect(True, True, "", 12, 444, 296, 44))
        self.assertIsNone(live_rect(True, True, "   \n ", 12, 444, 296, 44))
        self.assertIsNone(live_rect(True, False, "Wait 4 more seconds...", 12, 444, 296, 44))
        self.assertIsNone(live_rect(False, True, "Wait 4 more seconds...", 12, 444, 296, 44))
        self.assertEqual(live_rect(True, True, "Wait 4 more seconds...", 12, 444, 296, 44), (12, 444, 296, 44))


if __name__ == "__main__":
    unittest.main()
