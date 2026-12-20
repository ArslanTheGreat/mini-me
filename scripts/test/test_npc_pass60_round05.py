import unittest
from npc_pass60_helpers import people


class NpcPass60Round05(unittest.TestCase):
    def test_zone_attribute_change_clears_queue(self):
        src = people()
        self.assertIn('for _, attribute in ipairs({ "HG_CaveArea", "HG_Zone" }) do', src)
        self.assertIn("plr:GetAttributeChangedSignal(attribute):Connect(function() facingTurnClear() end)", src)
        self.assertIn("Players.PlayerAdded:Connect(function(plr) facingTurnWatchPlayer(plr) end)", src)


if __name__ == "__main__":
    unittest.main()
