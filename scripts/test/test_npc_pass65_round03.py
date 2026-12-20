import unittest
from npc_pass65_helpers import (
    attrs_for, crosses, fit_live_travel, pairwise_clear, publish_rect, talkbox, travel_line,
)


class NpcPass65Round03(unittest.TestCase):
    def test_travel_candidates_are_tried_and_320_is_clear(self):
        src = talkbox()
        for needle in [
            "-- Pass 65 target 1: also try clear bands under and above the live travel wait line.",
            "table.insert(candidates, { x = r.x, y = travelLine.y - HudLayout.TALK_GAP - r.h, w = r.w, h = r.h })",
            "table.insert(candidates, { x = r.x, y = travelLine.y + travelLine.h + HudLayout.TALK_GAP, w = r.w, h = r.h })",
        ]:
            self.assertIn(needle, src)
        banner = publish_rect(320)
        travel = travel_line(320, 568)
        fitted, gp, two_row, pub, tl = fit_live_travel(320, 568, attrs_for(True, False, True, banner), travel)
        self.assertIsNotNone(fitted)
        self.assertTrue(pairwise_clear(fitted, banner, travel, gp))
        self.assertEqual((pub, tl), (banner, travel))


if __name__ == "__main__":
    unittest.main()
