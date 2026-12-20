import unittest
from npc_pass62_helpers import talkbox


class NpcPass62Round02(unittest.TestCase):
    def test_triggered_talk_prompt_disabled_while_held(self):
        src = talkbox()
        for needle in [
            "promptService.PromptTriggered:Connect(function(prompt) if isTalkPrompt(prompt) then -- Pass 62 target 1: a talk prompt triggered under a held key waits for release. if talkInputDown then heldForRelease[prompt] = true holdTalkPrompt(prompt)",
            "-- Pass 62 target 1: keep the triggered prompt off while the key stays down.",
            "heldForRelease[prompt] and talkInputDown",
        ]:
            self.assertIn(needle, src)


if __name__ == "__main__":
    unittest.main()
