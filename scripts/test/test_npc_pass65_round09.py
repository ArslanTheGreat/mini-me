import unittest
from npc_pass65_helpers import (
    attrs_for, fit_live_travel, pairwise_clear, publish_rect, read, TALKBOX_BETA, travel_line,
)


class NpcPass65Round09(unittest.TestCase):
    def test_talk_open_during_wait_line_stays_put_when_countdown_ends(self):
        for w, h in [(320, 568), (360, 640)]:
            banner = publish_rect(w)
            travel = travel_line(w, h)
            attrs = attrs_for(True, False, True, banner)
            during, gp, two_row, pub, tl = fit_live_travel(w, h, attrs, travel)
            after, gp2, two_row2, pub2, tl2 = fit_live_travel(w, h, attrs, None)
            self.assertIsNotNone(during)
            self.assertEqual(during, after, (w, h))
            self.assertEqual(tl, travel)
            self.assertIsNone(tl2)
            self.assertTrue(pairwise_clear(during, pub, travel))
        raw = read(TALKBOX_BETA)
        self.assertNotIn("BETA_TravelNote", raw)
        self.assertNotIn('GetAttributeChangedSignal("BETA_TravelNote")', raw)
        self.assertIn("Pass 65 target 1", raw)


if __name__ == "__main__":
    unittest.main()
