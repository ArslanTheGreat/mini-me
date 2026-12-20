import unittest
from npc_pass66_helpers import DEEPWELL_BETA, DEEPWELL_MAP, deepwell_src, read


class NpcPass66Round05(unittest.TestCase):
    def test_target2_deepwell_prompt_custom_button_source(self):
        src = deepwell_src()
        for needle in [
            "Pass 66 target 2: the Deep Well world prompt gets a touch button in clear air",
            'promptGui.Name = "HG_DeepWellPrompt"',
            'wellPromptButton.Name = "DeepWellPromptButton"',
            'wellPromptButton.Position = UDim2.fromOffset(12, 110)',
            "prompt.Style = Enum.ProximityPromptStyle.Custom",
            'if prompt.Name ~= "Summon" or tostring(prompt.ObjectText or "") ~= "DEEP WELL" then return end',
        ]:
            self.assertIn(needle, src)
        self.assertEqual(read(DEEPWELL_BETA), read(DEEPWELL_MAP))


if __name__ == "__main__":
    unittest.main()
