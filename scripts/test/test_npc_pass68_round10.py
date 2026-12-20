import unittest
from npc_pass68_helpers import deepwell_src


class NpcPass68Round10(unittest.TestCase):
    def test_target1_ready_event_nil_is_safe_with_late_getter(self):
        src = deepwell_src()
        for needle in [
            'safeConnect("deepwell.readyEvent.OnClientEvent", function()',
            'if readyEvent ~= nil and readyEvent.Parent ~= nil then return readyEvent end',
            'return readyFolder:FindFirstChild("Ready")',
            'end, "OnClientEvent", function(dust)',
        ]:
            self.assertIn(needle, src)
        self.assertNotIn("readyEvent.OnClientEvent:Connect", src)


if __name__ == "__main__":
    unittest.main()
