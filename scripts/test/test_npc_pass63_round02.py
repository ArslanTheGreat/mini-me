import unittest
from npc_pass63_helpers import HUD_LAYOUT_BETA, HUD_LAYOUT_MAP, read


class NpcPass63Round02(unittest.TestCase):
    def test_boofy_round_14_and_16_bar_work_is_kept(self):
        for path in (HUD_LAYOUT_BETA, HUD_LAYOUT_MAP):
            src = read(path)
            for needle in [
                "function HudLayout.bottomBar(vp, count: number?)",
                "twoRow=true",
                "twoRow=false",
                "Round 16:",
                "local bar = H.bottomBar(vp)",
                "function HudLayout.plan(vp,topInset)",
            ]:
                self.assertIn(needle, src, path)
            self.assertNotIn("function HudLayout.hintBanner", src, path)


if __name__ == "__main__":
    unittest.main()
