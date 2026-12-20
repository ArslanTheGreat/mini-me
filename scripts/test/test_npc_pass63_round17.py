import unittest
from npc_pass62_helpers import ride_after_bump
from npc_pass63_helpers import talkbox


class NpcPass63Round17(unittest.TestCase):
    def test_pass62_ride_is_restored_after_bump_mid_talk(self):
        self.assertTrue(ride_after_bump(True))
        self.assertTrue(ride_after_bump(False))
        src = talkbox()
        for needle in [
            "Pass 63 target 1",
            "local talkRideSnap = nil",
            "if talkRideSnap == nil then talkRideSnap = rideBeforeTalk end",
            "restoreRideState(talkRideSnap) talkRideSnap = nil",
            "RIDE_ATTRIBUTES = { \"HG_Ride\", \"HG_RideSpeed\", \"HG_RideBlocked\", \"HG_Gliding\" }",
        ]:
            self.assertIn(needle, src)


if __name__ == "__main__":
    unittest.main()
