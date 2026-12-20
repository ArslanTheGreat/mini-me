import unittest
from npc_pass61_helpers import PAIRS, read, talkbox, talkbox_raw


class NpcPass61Round09(unittest.TestCase):
    def test_talkbox_never_cancels_ride_or_changes_speed(self):
        src = talkbox()
        raw = talkbox_raw()
        self.assertIn("local RIDE_ATTRIBUTES = { \"HG_Ride\", \"HG_RideSpeed\", \"HG_RideBlocked\", \"HG_Gliding\" }", src)
        self.assertNotIn('player:SetAttribute("HG_Ride",', raw)
        self.assertNotIn('player:SetAttribute("HG_RideSpeed",', raw)
        self.assertNotIn('player:SetAttribute("HG_Riding",', raw)
        self.assertIn("if not riding and type(savedWalk) == \"number\"", src)
        self.assertIn("RIDE_ATTRIBUTES = { \"HG_Ride\", \"HG_RideSpeed\", \"HG_RideBlocked\", \"HG_Gliding\" }", src)


if __name__ == "__main__":
    unittest.main()
