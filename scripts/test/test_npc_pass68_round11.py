import unittest
from npc_pass68_helpers import deepwell_src


class NpcPass68Round11(unittest.TestCase):
    def test_target1_remote_and_prompt_child_signals_nil_are_safe(self):
        src = deepwell_src()
        for needle in [
            'safeConnect("deepwell.openRemote.OnClientEvent", openRemote, "OnClientEvent", function(s)',
            'safeConnect("deepwell.prompt.ancestry." .. tostring(prompt), prompt, "AncestryChanged", function(_, parent)',
            'safeConnect("deepwell.prompt.enabled." .. tostring(prompt), prompt, "GetPropertyChangedSignal", function()',
            'end, "Enabled")',
        ]:
            self.assertIn(needle, src)
        for old in ["openRemote.OnClientEvent:Connect", "prompt.AncestryChanged:Connect", 'prompt:GetPropertyChangedSignal("Enabled"):Connect']:
            self.assertNotIn(old, src)


if __name__ == "__main__":
    unittest.main()
