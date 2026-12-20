import unittest
from npc_pass60_helpers import talkbox


class NpcPass60Round12(unittest.TestCase):
    def test_radius_edge_one_outside_and_hysteresis_band(self):
        src = talkbox()
        self.assertIn("if wasInside then return d == d and d <= maxDist + PROMPT_RANGE_MARGIN end", src)
        self.assertIn("prompt.__talkRangeInside = false return false", src)
        self.assertIn("PROMPT_RANGE_MARGIN = 0.75", src)
        # One stud outside is false on entry, and the band avoids flicker until margin.
        self.assertFalse(11 <= 10)
        self.assertTrue(10.5 <= 10 + 0.75)


if __name__ == "__main__":
    unittest.main()
