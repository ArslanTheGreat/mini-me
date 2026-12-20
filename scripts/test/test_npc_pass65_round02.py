import unittest
from npc_pass65_helpers import talkbox


class NpcPass65Round02(unittest.TestCase):
    def test_fit_reads_travel_line_and_blocks_early_return_on_hit(self):
        src = talkbox()
        for needle in [
            "-- Pass 65 target 1: also read the live travel wait line and keep the talk box clear of it.",
            "local travelLine = liveTravelLine()",
            "local travelHit = type(travelLine) == \"table\" and HudLayout.crosses(r, travelLine)",
            "bannerHit = bannerHit or travelHit",
            "if not HudLayout.crosses(r, guide) then if not bannerHit then return r end end",
        ]:
            self.assertIn(needle, src)


if __name__ == "__main__":
    unittest.main()
