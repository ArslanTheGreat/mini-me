import unittest
from npc_pass68_helpers import FIXED_NIL_KEYS, deepwell_src


class NpcPass68Round18(unittest.TestCase):
    def test_target3_one_regression_key_per_fixed_nil(self):
        src = deepwell_src()
        for key in FIXED_NIL_KEYS:
            self.assertIn(key, src, key)
        live = "\n".join(line for line in src.splitlines() if not line.lstrip().startswith("--"))
        for bad in [
            "ProximityPromptService.PromptShown:Connect",
            "ProximityPromptService.PromptHidden:Connect",
            "UserInputService.WindowFocusReleased:Connect",
            "UserInputService.InputEnded:Connect",
            "player:GetAttributeChangedSignal(\"DW_Shards\"):Connect",
            "playerGui:GetAttributeChangedSignal(\"EdgeMenu\"):Connect",
            "openRemote.OnClientEvent:Connect",
            "gearOpen.Event:Connect",
            "readyEvent.OnClientEvent:Connect",
            "prompt.AncestryChanged:Connect",
            "camera:GetPropertyChangedSignal(\"ViewportSize\"):Connect",
        ]:
            self.assertNotIn(bad, live, bad)


if __name__ == "__main__":
    unittest.main()
