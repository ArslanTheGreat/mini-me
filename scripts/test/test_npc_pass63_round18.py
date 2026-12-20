import unittest
from npc_pass62_helpers import replacement_cycle
from npc_pass63_helpers import npctalk, talkbox


class NpcPass63Round18(unittest.TestCase):
    def test_pass62_replacement_mid_talk_still_relinks_new_model(self):
        holds, last = replacement_cycle(["Ada", "Bax"])
        self.assertEqual(holds, {"new": {"Ada": 25.0}})
        self.assertEqual(last, {"Ada": "new"})
        src = npctalk()
        for needle in [
            "Pass 62 target 4",
            "releaseHold(player, previous.who)",
            "local function closeLostSpeakers()",
            "pcall(NpcTalk.start)",
        ]:
            self.assertIn(needle, src)
        self.assertIn("Pass 63 target 1", talkbox())


if __name__ == "__main__":
    unittest.main()
