import unittest
from npc_pass61_helpers import npctalk_raw


class NpcPass61Round15(unittest.TestCase):
    def test_second_press_close_blocks_duplicate_but_manual_close_allows_reopen(self):
        src = npctalk_raw()
        self.assertIn("markPressClose(player, model, now)", src)
        self.assertEqual(src.count("markPressClose(player, model, now)"), 3)
        self.assertIn("local function markPressClose(player, model, now)", src)
        closed_start = src.index('if action == "closed" then')
        closed = src[closed_start:src.index("if okConnect then", closed_start)]
        self.assertNotIn("markPressClose", closed)
        self.assertIn("lastClose[player] = nil", closed)
        # Reopen at once after a manual X close is not blocked, because only the second-press close marks guard.
        self.assertIn("samePressClose(player, model, now)", src)
        self.assertEqual(src.count("samePressClose(player, model, now)"), 3)
        self.assertIn("local function samePressClose(player, model, now): boolean", src)


if __name__ == "__main__":
    unittest.main()
