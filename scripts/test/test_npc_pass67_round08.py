import unittest
from npc_pass67_helpers import deepwell_src


class NpcPass67Round08(unittest.TestCase):
    def test_target2_distance_and_range_arbitration_source(self):
        src = deepwell_src()
        for needle in [
            "local function promptDistance(prompt): number",
            'local root = ch and ch:FindFirstChild("HumanoidRootPart")',
            "elseif parent and parent:IsA(\"Model\") then pos = parent:GetPivot().Position",
            "return (pos - rootPos).Magnitude",
            "local function wellPromptInRange(prompt): boolean",
            "return d == d and d <= maxDist",
            "local function nearestOtherPrompt(wellPrompt)",
            "if nearest ~= nil and nearestDist <= wellDist then return nearest end",
        ]:
            self.assertIn(needle, src)


if __name__ == "__main__":
    unittest.main()
