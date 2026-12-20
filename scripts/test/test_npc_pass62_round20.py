import unittest
from npc_pass62_helpers import PAIRS, TARGETS, npctalk, read, talkbox, guidancehud, hudlayout


class NpcPass62Round20(unittest.TestCase):
    def test_all_changed_pairs_identical_and_all_four_markers(self):
        for name, (beta, mapcopy) in PAIRS.items():
            self.assertEqual(read(beta), read(mapcopy), name)
        self.assertIn("Pass 62 target 1", talkbox())
        self.assertIn("Pass 63 target 1", talkbox())
        self.assertIn("Pass 63 target 1", guidancehud())
        self.assertNotIn("HudLayout.hintBanner", hudlayout())
        self.assertNotIn("Pass 62 target 2", hudlayout())
        self.assertIn("Pass 62 target 3", talkbox())
        self.assertIn("Pass 62 target 4", npctalk())
        for name in TARGETS:
            self.assertTrue(read(PAIRS[name][0]))


if __name__ == "__main__":
    unittest.main()
