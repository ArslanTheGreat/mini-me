import unittest
from npc_pass61_helpers import PAIRS, read, talkbox


class NpcPass61Round01(unittest.TestCase):
    def test_edge_state_machine_helpers_and_map_copy(self):
        src = talkbox()
        for needle in [
            "-- Pass 61 target 1: live edge state machine keeps the prompt open through the 10.75 band.",
            "local talkPromptEdges = {}",
            "local function promptEdgeBase(prompt): number",
            "local function updateTalkPromptEdge(prompt): string",
            "local function clearTalkPromptEdge(prompt)",
            "workspace:SetAttribute(\"HG_TalkPromptShows\", talkPromptShows)",
            "workspace:SetAttribute(\"HG_TalkPromptClears\", talkPromptClears)",
        ]:
            self.assertIn(needle, src)
        self.assertEqual(read(PAIRS["TalkBox.luau"][0]), read(PAIRS["TalkBox.luau"][1]))


if __name__ == "__main__":
    unittest.main()
