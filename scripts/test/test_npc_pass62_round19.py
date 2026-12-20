import unittest
from npc_pass62_helpers import npctalk, replacement_cycle


class NpcPass62Round19(unittest.TestCase):
    def test_two_player_old_holds_cleaned_new_model_talkable(self):
        holds, last = replacement_cycle(["Ada", "Bax", "Cyn"])
        self.assertEqual(holds, {"new": {"Ada": 25.0}})
        self.assertEqual(last, {"Ada": "new"})
        src = npctalk()
        for needle in [
            "releaseHold(player, previous.who)",
            "local function closeLostSpeakers()",
            "finishGuidance(player, previous.who)",
            "wiredPrompts[prompt] = nil",
            "pcall(NpcTalk.start)",
        ]:
            self.assertIn(needle, src)


if __name__ == "__main__":
    unittest.main()
