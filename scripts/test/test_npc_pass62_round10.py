import unittest
from npc_pass62_helpers import PAIRS, crosses, hint_banner_rect, read, talkbox, guidancehud, hudlayout


class NpcPass62Round10(unittest.TestCase):
    def test_target2_markers_and_pair_parity(self):
        for name in ("TalkBox.luau", "GuidanceHud.luau", "HudLayout.luau"):
            self.assertEqual(read(PAIRS[name][0]), read(PAIRS[name][1]), name)
        self.assertIn("Pass 62 target 2", talkbox())
        self.assertIn("Pass 62 target 2", guidancehud())
        self.assertIn("Pass 62 target 2", hudlayout())
        for w in (240, 320, 360, 420):
            bx, by, bw, bh = hint_banner_rect(w)
            self.assertEqual((by, bh), (64, 30))
            self.assertAlmostEqual(bx + bw / 2, w / 2, places=3)


if __name__ == "__main__":
    unittest.main()
