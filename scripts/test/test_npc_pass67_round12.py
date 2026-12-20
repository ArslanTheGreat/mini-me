import unittest
from npc_pass67_helpers import deepwell_src


class NpcPass67Round12(unittest.TestCase):
    def test_target2_hidden_clears_other_and_restores_styles(self):
        src = deepwell_src()
        for needle in [
            "ProximityPromptService.PromptHidden:Connect(function(prompt)",
            "if prompt == selectedWellPrompt then selectWellPrompt(nil) end",
            "if otherShownPrompts[prompt] then otherShownPrompts[prompt] = nil restoreOtherStyle(prompt) safeRefreshWellPrompt() end",
            "local function restoreAllOtherStyles()",
            "restoreAllOtherStyles()",
        ]:
            self.assertIn(needle, src)


if __name__ == "__main__":
    unittest.main()
