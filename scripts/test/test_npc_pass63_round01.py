import unittest
from npc_pass63_helpers import HUD_LAYOUT_BETA, HUD_LAYOUT_MAP, hudlayout, read


class NpcPass63Round01(unittest.TestCase):
    def test_hudlayout_hint_banner_removed_from_both_copies(self):
        for path in (HUD_LAYOUT_BETA, HUD_LAYOUT_MAP):
            src = read(path)
            self.assertNotIn("Pass 62 target 2", src, path)
            self.assertNotIn("HudLayout.hintBanner", src, path)
            self.assertNotIn("function HudLayout.hintBanner", src, path)
        self.assertEqual(read(HUD_LAYOUT_BETA), read(HUD_LAYOUT_MAP))


if __name__ == "__main__":
    unittest.main()
