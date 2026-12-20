import unittest
from npc_pass64_helpers import attrs_for, publish_rect
from npc_pass66_helpers import blocker_key, talkbox, travel_line, watch_place


class NpcPass66Round03(unittest.TestCase):
    def test_target1_travel_line_appears_box_moves_once_without_jump(self):
        src = talkbox()
        for needle in [
            "Pass 66 targets 1 and 2: when the live travel line, banner or Deep Well prompt appears,",
            'local key = rectKey(publishedHintBanner()) .. "|" .. rectKey(liveTravelLine()) .. "|" .. rectKey(liveDeepWellPrompt())',
            "elseif key ~= lastBlockerKey then",
            "if box ~= nil and box.Visible == true then place() end",
        ]:
            self.assertIn(needle, src)
        attrs = attrs_for(False, False, True, publish_rect(320))
        none_key = blocker_key(attrs, None, None)
        line_key = blocker_key(attrs, travel_line(320, 568), None)
        key, first = watch_place(none_key, line_key, True)
        self.assertEqual(first, 1)
        key2, second = watch_place(key, line_key, True)
        self.assertEqual(second, 0)
        self.assertEqual(key2, key)


if __name__ == "__main__":
    unittest.main()
