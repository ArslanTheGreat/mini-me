import unittest
from npc_pass60_helpers import PAIRS, npctalk, people, read, talkbox


class NpcPass60Round20(unittest.TestCase):
    def test_beta_map_byte_identical_and_pass_markers(self):
        for name, (beta, mapcopy) in PAIRS.items():
            self.assertEqual(read(beta), read(mapcopy), name)
        self.assertIn("Pass 60 target 1", people())
        self.assertIn("Pass 60 target 2", talkbox())
        self.assertIn("Pass 60 target 3", talkbox())
        self.assertIn("Pass 60 target 4", npctalk())


if __name__ == "__main__":
    unittest.main()
