import unittest
from npc_pass66_helpers import away_expire, away_return, talkbox


class NpcPass66Round18(unittest.TestCase):
    def test_target4_expire_called_each_watch_reset_clears_and_away_marks(self):
        src = talkbox()
        for needle in [
            "local function refreshTalkPrompts() -- Pass 66 target 4: expire a held prompt after 30 seconds away before refreshing. pcall(function() expireAwayPrompts() end) local blocked = false",
            "expireAwayPrompts()",
            "heldTalkPrompts[prompt] = true markPromptAway(prompt)",
            "heldForRelease = {} talkPromptAway = {}",
            "local function resetTalkPromptState()",
        ]:
            self.assertIn(needle, src)
        before = away_return(20)
        self.assertFalse(before["expired"])
        self.assertFalse(before["stuck"])
        expired = away_expire(45)
        self.assertTrue(expired["expired"])
        self.assertTrue(expired["enabled"])
        self.assertFalse(expired["stuck"])


if __name__ == "__main__":
    unittest.main()
