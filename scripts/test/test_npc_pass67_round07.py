import unittest
from npc_pass67_helpers import deepwell_src


class NpcPass67Round07(unittest.TestCase):
    def test_target2_tracks_other_shown_prompts_separately(self):
        src = deepwell_src()
        for needle in [
            "-- Pass 67 target 2: track every other shown prompt so a nearer NPC prompt wins cleanly.",
            "local otherShownPrompts = {}",
            'if prompt.Name == "Summon" and tostring(prompt.ObjectText or "") == "DEEP WELL" then return end',
            "otherShownPrompts[prompt] = true safeRefreshWellPrompt()",
            "if otherShownPrompts[prompt] then otherShownPrompts[prompt] = nil restoreOtherStyle(prompt) safeRefreshWellPrompt() end",
        ]:
            self.assertIn(needle, src)


if __name__ == "__main__":
    unittest.main()
