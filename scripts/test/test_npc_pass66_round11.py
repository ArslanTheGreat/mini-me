import unittest
from npc_pass64_helpers import attrs_for, publish_rect
from npc_pass66_helpers import blocker_key, deepwell_prompt, talkbox, travel_line, watch_place


class NpcPass66Round11(unittest.TestCase):
    def test_target2_watch_key_replaces_once_when_deepwell_prompt_closes(self):
        src = talkbox()
        for needle in [
            "local lastBlockerKey = nil",
            "local function refreshTalkPrompts() -- Pass 66 target 4: expire a held prompt after 30 seconds away before refreshing. pcall(function() expireAwayPrompts() end) local blocked = false",
            "elseif key ~= lastBlockerKey then lastBlockerKey = key if box ~= nil and box.Visible == true then place() end end",
        ]:
            self.assertIn(needle, src)
        attrs = attrs_for(True, False, True, publish_rect(320))
        travel = travel_line(320, 568)
        well = deepwell_prompt(320, 568)
        k_well = blocker_key(attrs, travel, well)
        k_closed = blocker_key(attrs, travel, None)
        key, places = watch_place(k_well, k_closed, True)
        self.assertEqual(places, 1)
        self.assertEqual(key, k_closed)
        _, again = watch_place(key, k_closed, True)
        self.assertEqual(again, 0)


if __name__ == "__main__":
    unittest.main()
