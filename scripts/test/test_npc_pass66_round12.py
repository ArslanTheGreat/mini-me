import unittest
from npc_pass66_helpers import deepwell_src


class NpcPass66Round12(unittest.TestCase):
    def test_target2_deepwell_prompt_handlers_and_layout_source(self):
        src = deepwell_src()
        for needle in [
            "ProximityPromptService.PromptShown:Connect(function(prompt)",
            "ProximityPromptService.PromptHidden:Connect(function(prompt)",
            'if prompt.Name ~= "Summon" or tostring(prompt.ObjectText or "") ~= "DEEP WELL" then return end',
            'prompt:SetAttribute("DeepWellPromptGuard", true)',
            "heldWellPress:InputHoldBegin()",
            "prompt:InputHoldEnd()",
            "local function layoutWellPrompt()",
            "local width = math.min(340, math.max(160, viewportW() - 24))",
            "wellPromptButton.Position = UDim2.fromOffset((viewportW() - width) / 2, 110)",
            "layoutWellPrompt()",
            "UserInputService.WindowFocusReleased:Connect(finishWellPress)",
        ]:
            self.assertIn(needle, src)


if __name__ == "__main__":
    unittest.main()
