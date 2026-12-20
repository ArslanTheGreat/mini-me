import unittest
from npc_pass61_helpers import talkbox


class NpcPass61Round08(unittest.TestCase):
    def test_restore_only_writes_when_ride_signal_changed(self):
        src = talkbox()
        self.assertIn("if player:GetAttribute(name) ~= snap.player[name] then player:SetAttribute(name, snap.player[name]) end", src)
        self.assertIn("if ch:GetAttribute(name) ~= snap.character[name] then ch:SetAttribute(name, snap.character[name]) end", src)
        # Old pass 56 ride guards remain.
        self.assertIn("-- Pass 56 target 3: do not zero walk speed while the player is riding. if ridingNow() then", src)
        self.assertIn("-- Pass 56 target 3: closing a hint while riding must not overwrite the ride speed. local riding = ridingNow()", src)


if __name__ == "__main__":
    unittest.main()
