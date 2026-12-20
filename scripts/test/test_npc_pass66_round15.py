import unittest
from npc_pass66_helpers import AWAY_SECONDS, talkbox


class NpcPass66Round15(unittest.TestCase):
    def test_target4_away_timer_and_expire_helpers_source(self):
        src = talkbox()
        for needle in [
            "Pass 66 target 4: a held prompt that stays away for 30 seconds expires clean.",
            "local TALK_PROMPT_AWAY_SECONDS = 30",
            "local talkPromptAway = {}",
            "local function markPromptAway(prompt)",
            "local function clearPromptAway(prompt)",
            "local function expireAwayPrompts()",
            "if type(since) == \"number\" and now - since >= TALK_PROMPT_AWAY_SECONDS then table.insert(expired, prompt) end",
            "talkPromptAway[prompt] = nil heldForRelease[prompt] = nil heldTalkPrompts[prompt] = nil",
        ]:
            self.assertIn(needle, src)
        self.assertEqual(AWAY_SECONDS, 30)


if __name__ == "__main__":
    unittest.main()
