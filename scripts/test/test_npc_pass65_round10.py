import unittest
from npc_pass65_helpers import (
    attrs_for, fit_live_travel, inside_view, pairwise_clear, publish_rect, talkbox, travel_line,
)


class NpcPass65Round10(unittest.TestCase):
    def test_target2_both_readable_and_nothing_clips_at_countdown_end(self):
        for w, h in [(320, 568), (360, 640)]:
            travel = travel_line(w, h)
            self.assertTrue(inside_view(w, h, travel), (w, h, travel))
            attrs = attrs_for(True, False, True, publish_rect(w))
            during, gp, two_row, pub, tl = fit_live_travel(w, h, attrs, travel)
            self.assertTrue(inside_view(w, h, during), (w, h, during))
            self.assertTrue(pairwise_clear(during, pub, travel))
            after, _, _, _, tl2 = fit_live_travel(w, h, attrs, None)
            self.assertEqual(during, after)
            self.assertIsNone(tl2)
        src = talkbox()
        self.assertIn("-- Pass 65 target 1: also read the live travel wait line and keep the talk box clear of it.", src)
        self.assertIn("Pass 65 target 1", src)


if __name__ == "__main__":
    unittest.main()
