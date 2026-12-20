import unittest
from npc_pass61_helpers import talkbox


class NpcPass61Round03(unittest.TestCase):
    def test_watch_updates_edges_every_frame_keeps_old_gate_pin(self):
        src = talkbox()
        self.assertIn("local function watch() -- Pass 57 targets 1 and 2: run the prompt gate even while the talk box is closed. pcall(function() refreshTalkPrompts() end) -- Pass 61 target 1: update live prompt edges every frame for clean enter and clear. pcall(function() local activeEdges = {} for prompt in pairs(talkPromptEdges) do table.insert(activeEdges, prompt) end", src)
        self.assertIn("local edgeState = updateTalkPromptEdge(prompt) if edgeState == \"gone\" or edgeState == \"unknown\" then talkPromptEdges[prompt] = nil end", src)


if __name__ == "__main__":
    unittest.main()
