import unittest
from npc_pass67_helpers import deepwell_src


class NpcPass67Round02(unittest.TestCase):
    def test_target1_refresh_gates_on_page_and_prompt_gui_visibility(self):
        src = deepwell_src()
        for needle in [
            "if alive and not pageOpenNow() and not travelWaitActive() and wellPromptInRange(selectedWellPrompt) then",
            "wellPromptButton.Visible = true promptGui.Enabled = true",
            "wellPromptButton.Visible = false promptGui.Enabled = false",
            'playerGui:GetAttributeChangedSignal("EdgeMenu"):Connect(safeRefreshWellPrompt)',
            'playerGui:GetAttributeChangedSignal("HG_RevealCardOpen"):Connect(safeRefreshWellPrompt)',
        ]:
            self.assertIn(needle, src)


if __name__ == "__main__":
    unittest.main()
