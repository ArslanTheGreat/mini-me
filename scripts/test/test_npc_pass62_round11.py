import unittest
from npc_pass62_helpers import talkbox, talkbox_raw


class NpcPass62Round11(unittest.TestCase):
    def test_talk_ride_snapshot_kept_and_restored_on_close(self):
        src = talkbox()
        raw = talkbox_raw()
        for needle in [
            "-- Pass 62 target 3: keep the snapshot from talk open so a bump or jump mid talk cannot replace it.",
            "local talkRideSnap = nil",
            "if talkRideSnap == nil then talkRideSnap = rideBeforeTalk end",
            "-- Pass 62 target 3: undo any mid-talk bump or jump write and restore the pre-talk ride state.",
            "if talkRideSnap ~= nil then restoreRideState(talkRideSnap) talkRideSnap = nil end",
            "restoreRideState(rideBeforeTalk)",
            "restoreRideState(rideBeforeHide)",
        ]:
            self.assertIn(needle, src)
        self.assertNotIn('player:SetAttribute("HG_Ride",', raw)


if __name__ == "__main__":
    unittest.main()
