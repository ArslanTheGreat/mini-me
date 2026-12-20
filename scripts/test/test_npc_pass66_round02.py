import unittest
from npc_pass64_helpers import attrs_for, publish_rect
from npc_pass66_helpers import fit_four, live_rect, pairwise_clear, talkbox, travel_line


class NpcPass66Round02(unittest.TestCase):
    def test_target1_hidden_or_empty_line_reserves_no_talk_space(self):
        src = talkbox()
        self.assertIn("Pass 66 target 1", src)
        w, h = 320, 568
        pub_attrs = attrs_for(False, False, True, publish_rect(w))
        empty = live_rect(True, True, "", *travel_line(w, h))
        hidden = live_rect(True, False, "Wait 2 more seconds...", *travel_line(w, h))
        without, *_ = fit_four(w, h, pub_attrs, None, None)
        with_empty, *_ = fit_four(w, h, pub_attrs, empty, None)
        with_hidden, *_ = fit_four(w, h, pub_attrs, hidden, None)
        self.assertIsNotNone(without)
        self.assertEqual(without, with_empty)
        self.assertEqual(without, with_hidden)
        self.assertEqual(len(with_empty), 4)


if __name__ == "__main__":
    unittest.main()
