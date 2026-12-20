import unittest
from npc_pass62_helpers import hold_cycle
from npc_pass63_helpers import talkbox


class NpcPass63Round14(unittest.TestCase):
    def test_pass62_held_key_still_opens_once_after_revert(self):
        self.assertEqual(hold_cycle(120, held=True, released=False), (1, 0, False, False))
        self.assertEqual(hold_cycle(1, held=True, released=True), (1, 0, True, True))
        src = talkbox()
        for needle in [
            "Pass 63 target 1",
            "holdTalkPrompt(prompt)",
            "restoreHeldForRelease()",
            "PromptTriggered:Connect(function(prompt) if isTalkPrompt(prompt) then",
        ]:
            self.assertIn(needle, src)


if __name__ == "__main__":
    unittest.main()
