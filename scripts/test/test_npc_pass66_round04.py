import unittest
from npc_pass64_helpers import attrs_for, publish_rect
from npc_pass66_helpers import blocker_key, fit_four, pairwise_clear, talkbox, travel_line, watch_place


class NpcPass66Round04(unittest.TestCase):
    def test_target1_travel_line_rect_in_fit_and_watch_closed_no_move(self):
        src = talkbox()
        for needle in [
            "local travelLine = liveTravelLine()",
            'if type(travelLine) == "table" then clear = clear and not HudLayout.crosses(c, travelLine) end',
            "if lastBlockerKey == nil then lastBlockerKey = key",
        ]:
            self.assertIn(needle, src)
        w, h = 320, 568
        attrs = attrs_for(True, False, True, publish_rect(w))
        travel = travel_line(w, h)
        fitted, gp, _, pub, _, _ = fit_four(w, h, attrs, travel, None)
        self.assertIsNotNone(fitted)
        self.assertTrue(pairwise_clear(fitted, pub, travel, gp))
        none_key = blocker_key(attrs, None, None)
        line_key = blocker_key(attrs, travel, None)
        _, closed_places = watch_place(none_key, line_key, False)
        self.assertEqual(closed_places, 0)


if __name__ == "__main__":
    unittest.main()
