import unittest
from npc_pass62_helpers import hold_cycle, ride_after_bump
from npc_pass63_helpers import (
    BOARD_BOOFY, HUD_LAYOUT_BETA, HUD_LAYOUT_MAP, guidancehud, manifest, read,
    sha256, talkbox,
)


class NpcPass63Round20(unittest.TestCase):
    def test_pass63_end_to_end_static_contract(self):
        recorded = manifest()["files"]
        for path, digest in recorded.items():
            self.assertEqual(sha256(path), digest, path)
        for path in (HUD_LAYOUT_BETA, HUD_LAYOUT_MAP):
            self.assertNotIn("hintBanner", read(path), path)
        self.assertIn("publishHintBanner(hb)", guidancehud())
        self.assertIn("publishedHintBanner()", talkbox())
        self.assertTrue(read(BOARD_BOOFY).startswith("### [2026-12-20"))
        self.assertEqual(hold_cycle(100, held=True, released=False), (1, 0, False, False))
        self.assertTrue(ride_after_bump(True))


if __name__ == "__main__":
    unittest.main()
