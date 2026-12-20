import unittest
from npc_pass63_helpers import BOARD_BOOFY, read


class NpcPass63Round10(unittest.TestCase):
    def test_hud_note_is_newest_and_save_lock_was_not_edited_by_us(self):
        board = read(BOARD_BOOFY)
        self.assertTrue(board.startswith("### [2026-12-20"))
        self.assertIn("HUD note", board[:500])
        save_lock = read("SAVE-LOCK.md")
        self.assertNotIn("hintBanner", save_lock)
        self.assertNotIn("pass 63", save_lock.lower())


if __name__ == "__main__":
    unittest.main()
