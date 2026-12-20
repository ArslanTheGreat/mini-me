import unittest
from npc_pass67_helpers import deepwell_src


class NpcPass67Round19(unittest.TestCase):
    def test_target4_refresh_signals_heartbeat_and_page_close_ordering(self):
        src = deepwell_src()
        for needle in [
            'player:GetAttributeChangedSignal("BETA_TravelNote"):Connect(safeRefreshWellPrompt)',
            "RunService.Heartbeat:Connect(safeRefreshWellPrompt)",
            "local RunService = game:GetService(\"RunService\")",
            "local function safeRefreshWellPrompt() pcall(function() refreshWellPrompt() end) end",
            'if not prompt or not prompt:IsA("ProximityPrompt") then return end',
        ]:
            self.assertIn(needle, src)


if __name__ == "__main__":
    unittest.main()
