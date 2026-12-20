import unittest
from npc_pass65_helpers import (
    attrs_for, fit_live_travel, pairwise_clear, publish_rect, talkbox, travel_line,
)


class NpcPass65Round04(unittest.TestCase):
    def test_clear_loop_excludes_travel_line_and_360_is_clear(self):
        src = talkbox()
        for needle in [
            "if type(travelLine) == \"table\" then clear = clear and not HudLayout.crosses(c, travelLine) end",
            "if okBar and type(bar) == \"table\" then",
        ]:
            self.assertIn(needle, src)
        banner = publish_rect(360)
        travel = travel_line(360, 640)
        fitted, gp, two_row, pub, tl = fit_live_travel(360, 640, attrs_for(True, False, True, banner), travel)
        self.assertIsNotNone(fitted)
        self.assertTrue(pairwise_clear(fitted, banner, travel, gp))
        self.assertEqual(tl, travel)


if __name__ == "__main__":
    unittest.main()
