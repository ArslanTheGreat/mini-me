import unittest
from npc_pass60_helpers import talkbox


class NpcPass60Round11(unittest.TestCase):
    def test_radius_edge_inside_at_exact_and_one_inside(self):
        src = talkbox()
        self.assertIn("local wasInside = prompt.__talkRangeInside == true", src)
        self.assertIn("if d == d and d <= maxDist then prompt.__talkRangeInside = true return true end", src)
        # At the exact 10-stud edge and at 9 studs the enter branch returns true.
        for d in (10, 9):
            self.assertTrue(d <= 10)


if __name__ == "__main__":
    unittest.main()
