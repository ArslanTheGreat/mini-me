import unittest
from npc_pass67_helpers import deepwell_src


class NpcPass67Round16(unittest.TestCase):
    def test_target4_travel_wait_line_gate_source(self):
        src = deepwell_src()
        for needle in [
            "-- Pass 67 target 4: the travel wait line holds the Deep Well prompt until it clears.",
            "local function travelWaitActive(): boolean",
            'local lineGui = playerGui:FindFirstChild("HG_TravelLine")',
            'local label = lineGui:FindFirstChildWhichIsA("TextLabel", true)',
            'return string.match(text, "^%s*Wait ") ~= nil',
            "not travelWaitActive()",
        ]:
            self.assertIn(needle, src)


if __name__ == "__main__":
    unittest.main()
