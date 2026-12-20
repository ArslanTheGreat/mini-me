import unittest
from npc_pass68_helpers import deepwell_src


class NpcPass68Round09(unittest.TestCase):
    def test_target1_gear_open_nil_is_safe_with_late_getter(self):
        src = deepwell_src()
        for needle in [
            'safeConnect("deepwell.gearOpen.Event", function()',
            'return ReplicatedStorage:FindFirstChild("GearOpen")',
            'end, "Event", function() closeDeepWell() end)',
        ]:
            self.assertIn(needle, src)
        # The old guard never indexed a nil gearOpen.
        self.assertNotIn("if gearOpen then\n\tgearOpen.Event:Connect", src)


if __name__ == "__main__":
    unittest.main()
