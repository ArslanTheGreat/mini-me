import unittest
from npc_pass62_helpers import npctalk, replacement_cycle


class NpcPass62Round16(unittest.TestCase):
    def test_lost_speaker_and_dead_model_release_old_hold(self):
        src = npctalk()
        for needle in [
            "-- Pass 62 target 4: a replaced or respawned speaker releases the old hold at once.",
            "releaseHold(player, previous.who)",
            "-- Pass 62 target 4: close a talk whose speaker model vanished or was replaced.",
            "pcall(closeLostSpeakers) local now = os.clock()",
        ]:
            self.assertIn(needle, src)
        holds, last = replacement_cycle(["Ada", "Bax"])
        self.assertNotIn("old", holds)
        self.assertEqual(last, {"Ada": "new"})
        self.assertNotIn("Bax", last)
        self.assertEqual(holds, {"new": {"Ada": 25.0}})


if __name__ == "__main__":
    unittest.main()
