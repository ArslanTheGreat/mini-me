import unittest
from npc_pass62_helpers import ride_after_bump, talkbox


class NpcPass62Round13(unittest.TestCase):
    def test_jump_mid_talk_keeps_ride_and_speed(self):
        self.assertTrue(ride_after_bump(True))
        src = talkbox()
        for needle in [
            "-- Pass 56 target 3: do not zero walk speed while the player is riding.",
            "-- Pass 56 target 3: closing a hint while riding must not overwrite the ride speed.",
            "if not riding and type(savedWalk) == \"number\"",
            "restoreRideState(talkRideSnap)",
        ]:
            self.assertIn(needle, src)


if __name__ == "__main__":
    unittest.main()
