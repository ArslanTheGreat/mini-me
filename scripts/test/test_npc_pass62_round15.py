import unittest
from npc_pass62_helpers import PAIRS, read, talkbox, talkbox_raw


class NpcPass62Round15(unittest.TestCase):
    def test_target3_markers_no_ride_drop_and_parity(self):
        self.assertEqual(read(PAIRS["TalkBox.luau"][0]), read(PAIRS["TalkBox.luau"][1]))
        src = talkbox()
        raw = talkbox_raw()
        self.assertIn("Pass 62 target 3", src)
        self.assertNotIn('player:SetAttribute("HG_Ride", nil)', raw)
        self.assertNotIn('player:SetAttribute("HG_Ride",', raw)
        self.assertNotIn('player:SetAttribute("HG_RideSpeed",', raw)
        self.assertIn("RIDE_ATTRIBUTES = { \"HG_Ride\", \"HG_RideSpeed\", \"HG_RideBlocked\", \"HG_Gliding\" }", src)


if __name__ == "__main__":
    unittest.main()
