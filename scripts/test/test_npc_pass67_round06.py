import unittest
from npc_pass67_helpers import deepwell_src


class NpcPass67Round06(unittest.TestCase):
    def test_target1_close_order_hooks_and_one_show_path(self):
        src = deepwell_src()
        for needle in [
            "local function nearestOtherPrompt(wellPrompt)",
            "local function refreshWellPrompt()",
            "local function safeRefreshWellPrompt()",
            "ProximityPromptService.PromptShown:Connect(function(prompt)",
            "selectWellPrompt(prompt)",
            "playerGui:GetAttributeChangedSignal(\"EdgeMenu\"):Connect(safeRefreshWellPrompt)",
            "playerGui:GetAttributeChangedSignal(\"HG_RevealCardOpen\"):Connect(safeRefreshWellPrompt)",
            "RunService.Heartbeat:Connect(safeRefreshWellPrompt)",
        ]:
            self.assertIn(needle, src)


if __name__ == "__main__":
    unittest.main()
