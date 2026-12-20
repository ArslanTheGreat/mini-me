import unittest
from npc_pass61_helpers import npctalk


class NpcPass61Round14(unittest.TestCase):
    def test_close_guard_state_clears_on_reset_leave_and_reopen(self):
        src = npctalk()
        self.assertIn("releaseStaleTalks(player, nil) pcall(function() last[player] = nil lastClose[player] = nil end)", src)
        self.assertIn("last[player] = nil lastClose[player] = nil local links = playerLifeLinks[player]", src)
        self.assertIn("last[player] = nil lastClose[player] = nil end end) end)", src)
        self.assertIn("pcall(function() lastClose[player] = nil end) pcall(function() last[player] = { who = model, at = now } end)", src)
        self.assertEqual(src.count("pcall(function() lastClose[player] = nil end) pcall(function() last[player] = { who = model, at = now } end)"), 2)


if __name__ == "__main__":
    unittest.main()
