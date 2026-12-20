import unittest
from npc_pass61_helpers import PAIRS, npctalk, read, talkbox


class NpcPass61Round20(unittest.TestCase):
    def test_beta_map_parity_and_pass61_markers(self):
        for name, (beta, mapcopy) in PAIRS.items():
            self.assertEqual(read(beta), read(mapcopy), name)
        self.assertIn("Pass 61 target 1", talkbox())
        self.assertIn("Pass 61 target 2", talkbox())
        self.assertIn("Pass 61 target 3", npctalk())
        self.assertIn("Pass 61 target 4", npctalk())


if __name__ == "__main__":
    unittest.main()
