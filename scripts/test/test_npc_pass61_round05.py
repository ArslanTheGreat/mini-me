import unittest
from npc_pass61_helpers import edge_cycle, talkbox


class NpcPass61Round05(unittest.TestCase):
    def test_strafe_across_edge_and_band_gives_one_open_one_clear_per_cycle(self):
        src = talkbox()
        self.assertIn("if prompt.__talkEdgeOpen ~= true then prompt.__talkEdgeOpen = true talkPromptShows += 1", src)
        self.assertIn("if prompt.__talkRangeInside == true or prompt.__talkEdgeOpen == true then clearTalkPromptEdge(prompt)", src)
        # Oscillation around the edge and band in one entry cycle: 10, 9.5, 10.4, 10.7 -> one open, then 10.8 -> one clear.
        shows, clears, states = edge_cycle([10, 9.5, 10.4, 10.7, 10.6, 9.8, 10.4, 10.8])
        self.assertEqual((shows, clears), (1, 1))
        self.assertEqual(states[:4], ["inside", "inside", "band", "band"])
        self.assertEqual(states[-1], "outside")
        # Two full cycles give exactly two opens and two clears.
        shows2, clears2, _ = edge_cycle([11, 10, 9.5, 10.4, 10.7, 10.8, 10.2, 9.8, 10.6, 11.0])
        self.assertEqual((shows2, clears2), (2, 2))


if __name__ == "__main__":
    unittest.main()
