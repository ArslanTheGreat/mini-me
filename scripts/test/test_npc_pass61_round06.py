import unittest
from npc_pass61_helpers import PAIRS, read, talkbox


class NpcPass61Round06(unittest.TestCase):
    def test_ride_snapshot_helpers_exist_and_pairs_match(self):
        src = talkbox()
        for needle in [
            "-- Pass 61 target 2: snapshot the ride before talk changes and restore it after close if anything moved.",
            "local RIDE_ATTRIBUTES = { \"HG_Ride\", \"HG_RideSpeed\", \"HG_RideBlocked\", \"HG_Gliding\" }",
            "local function captureRideState()",
            "local function restoreRideState(snap)",
            "if not ridingNow() then return end",
        ]:
            self.assertIn(needle, src)
        self.assertEqual(read(PAIRS["TalkBox.luau"][0]), read(PAIRS["TalkBox.luau"][1]))


if __name__ == "__main__":
    unittest.main()
