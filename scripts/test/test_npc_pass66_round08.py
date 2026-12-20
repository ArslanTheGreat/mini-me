import unittest
from npc_pass66_helpers import talkbox


class NpcPass66Round08(unittest.TestCase):
    def test_target2_talkbox_reads_live_deepwell_prompt_rect(self):
        src = talkbox()
        for needle in [
            "Pass 66 target 2: read the live Deep Well prompt button so the talk box never sits on it.",
            "local function liveDeepWellPrompt()",
            'local promptGui = ph and ph:FindFirstChild("HG_DeepWellPrompt")',
            'local button = promptGui:FindFirstChild("DeepWellPromptButton")',
            'if not button or button.Visible == false or button.Parent == nil then return nil end',
            "if w <= 0 or h <= 0 then return nil end",
            "return { x = x, y = y, w = w, h = h }",
        ]:
            self.assertIn(needle, src)


if __name__ == "__main__":
    unittest.main()
