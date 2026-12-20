import unittest
from npc_pass63_helpers import (
    PAIRS, guidancehud, hudlayout, read, talkbox,
)


class NpcPass63Round19(unittest.TestCase):
    def test_all_seven_pairs_identical_and_pass63_contract_in_place(self):
        for name, (beta, mapcopy) in PAIRS.items():
            self.assertEqual(read(beta), read(mapcopy), name)
        self.assertNotIn("hintBanner", hudlayout())
        self.assertNotIn("Pass 62 target 2", hudlayout())
        self.assertIn("Pass 63 target 1", guidancehud())
        self.assertIn("Pass 63 target 1", talkbox())
        self.assertIn('SetAttribute("HintBannerX"', guidancehud())
        self.assertIn('GetAttribute("HintBannerX")', talkbox())
        self.assertNotIn("HudLayout.hintBanner", guidancehud())
        self.assertNotIn("HudLayout.hintBanner", talkbox())


if __name__ == "__main__":
    unittest.main()
