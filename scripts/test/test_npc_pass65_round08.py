import unittest
from npc_pass65_helpers import TALKBOX_BETA, TALKBOX_MAP, read, talkbox


class NpcPass65Round08(unittest.TestCase):
    def test_target1_talkbox_pairs_identical_and_marked(self):
        self.assertEqual(read(TALKBOX_BETA), read(TALKBOX_MAP))
        src = talkbox()
        self.assertIn("Pass 65 target 1", src)
        self.assertIn("local function liveTravelLine()", src)
        self.assertIn("Pass 64 target 3", src)
        self.assertIn("Pass 63 target 1", src)


if __name__ == "__main__":
    unittest.main()
