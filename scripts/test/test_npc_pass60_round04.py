import unittest
from npc_pass60_helpers import people


class NpcPass60Round04(unittest.TestCase):
    def test_player_leaving_clears_queue_and_hooks(self):
        src = people()
        self.assertIn("Players.PlayerRemoving:Connect(function(plr) facingTurnClear() facingZoneDisconnect(plr) end)", src)
        self.assertIn("local function facingZoneDisconnect(plr)", src)
        self.assertIn("local facingZoneHooks = {}", src)


if __name__ == "__main__":
    unittest.main()
