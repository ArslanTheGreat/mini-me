import unittest
from npc_pass63_helpers import BOARD_BOOFY, read


class NpcPass63Round09(unittest.TestCase):
    def test_board_boofy_has_the_hud_note_in_our_words(self):
        board = read(BOARD_BOOFY)
        first = board.split("### [2026-12-19 03:47 UTC]", 1)[0]
        for needle in [
            "FROM: BUFFY - HUD NOTE",
            "our pass 62 touched a read-only HUD file by mistake",
            "our part is reverted in pass 63",
            "nothing of Boofy's was removed",
            "leaves Boofy's own round 14 and round 16 bar work",
            "`SAVE-LOCK.md` untouched",
        ]:
            self.assertIn(needle, first)
        self.assertIn("### [2026-12-19 03:47 UTC] FROM: BUFFY - BETA", board)


if __name__ == "__main__":
    unittest.main()
