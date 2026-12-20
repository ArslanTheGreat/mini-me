import unittest
from npc_pass61_helpers import npctalk


class NpcPass61Round16(unittest.TestCase):
    def test_range_walk_constants_and_position_helpers_exist(self):
        src = npctalk()
        for needle in [
            "-- Pass 61 target 4: hold the speaker while the player stays in range, and close clean if it walks out.",
            "NpcTalk.RANGE_MARGIN = 0.75",
            "local function modelTalkPosition(model)",
            "local function playerTalkPosition(player)",
            "for _, name in ipairs({ \"HumanoidRootPart\", \"Head\", \"Torso\" }) do",
            "local pivot = model:GetPivot()",
        ]:
            self.assertIn(needle, src)


if __name__ == "__main__":
    unittest.main()
