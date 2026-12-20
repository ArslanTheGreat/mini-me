import unittest
from npc_pass62_helpers import ride_after_bump, talkbox


class NpcPass62Round12(unittest.TestCase):
    def test_bump_mid_talk_restores_exact_ride_state(self):
        self.assertTrue(ride_after_bump(True))
        self.assertTrue(ride_after_bump(False))
        src = talkbox()
        self.assertIn("for _, name in ipairs(RIDE_ATTRIBUTES) do if player:GetAttribute(name) ~= snap.player[name] then player:SetAttribute(name, snap.player[name])", src)
        self.assertIn("restoreRideState(talkRideSnap)", src)


if __name__ == "__main__":
    unittest.main()
