import unittest
from npc_pass61_helpers import talkbox


class NpcPass61Round07(unittest.TestCase):
    def test_open_and_close_guard_ride_around_old_pins(self):
        src = talkbox()
        self.assertIn("-- Pass 61 target 2: opening a talk while riding keeps the ride signals unchanged. local rideBeforeTalk = captureRideState() -- Pass 36 round 17: guard the stopWalk call inside pcall. pcall(function() stopWalk() end) restoreRideState(rideBeforeTalk)", src)
        self.assertIn("-- Pass 61 target 2: closing a talk leaves the ride exactly as it was. local rideBeforeHide = captureRideState() -- Pass 32 round 19: guard the giveWalkBack call inside pcall. pcall(function() giveWalkBack() end) restoreRideState(rideBeforeHide)", src)


if __name__ == "__main__":
    unittest.main()
