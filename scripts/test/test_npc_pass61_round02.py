import unittest
from npc_pass61_helpers import talkbox


class NpcPass61Round02(unittest.TestCase):
    def test_prompt_shown_and_hidden_track_one_open_and_one_clear(self):
        src = talkbox()
        self.assertIn("promptService.PromptShown:Connect(function(prompt) if isTalkPrompt(prompt) then -- Pass 61 target 1: mark the single open and hold the edge band. updateTalkPromptEdge(prompt) if talkPromptGateBlocked or otherKeyCooling() then", src)
        self.assertIn("promptService.PromptHidden:Connect(function(prompt) if otherKeyPrompts[prompt] then otherKeyPrompts[prompt] = nil refreshTalkPrompts() elseif isTalkPrompt(prompt) then -- Pass 61 target 1: count one clear only when the prompt really left the band. local state = updateTalkPromptEdge(prompt)", src)
        self.assertIn("if state == \"outside\" or state == \"gone\" then talkPromptEdges[prompt] = nil end", src)


if __name__ == "__main__":
    unittest.main()
