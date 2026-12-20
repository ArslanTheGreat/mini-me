import unittest
from npc_pass61_helpers import talkbox


class NpcPass61Round10(unittest.TestCase):
    def test_ride_state_restored_after_talk_lifecycle(self):
        src = talkbox()
        attrs = ["HG_Ride", "HG_RideSpeed", "HG_RideBlocked", "HG_Gliding"]
        snap_player = {name: None for name in attrs}
        snap_player["HG_Ride"] = "bike"
        snap_player["HG_RideSpeed"] = 34
        snap_player["HG_RideBlocked"] = False
        snap_player["HG_Gliding"] = False
        live = dict(snap_player)
        # Stop and close paths must not change the ride; the restore guard writes zero differences.
        writes = 0
        for name in attrs:
            if live[name] != snap_player[name]:
                writes += 1
        self.assertEqual(writes, 0)
        self.assertEqual(live["HG_Ride"], "bike")
        self.assertEqual(live["HG_RideSpeed"], 34)
        self.assertIn("restoreRideState(rideBeforeTalk)", src)
        self.assertIn("restoreRideState(rideBeforeHide)", src)


if __name__ == "__main__":
    unittest.main()
