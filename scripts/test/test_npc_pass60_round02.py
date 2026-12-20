import unittest
from npc_pass60_helpers import people


class NpcPass60Round02(unittest.TestCase):
    def test_untrack_drops_facing_turn_before_remove(self):
        src = people()
        self.assertIn("if tracked[i].model == model then -- Pass 60 target 1: a removed model also leaves the facing turn queue. if dropFacingTurn then pcall(dropFacingTurn, tracked[i]) end", src)
        self.assertLess(src.index("pcall(dropFacingTurn, tracked[i])"), src.index("local function untrack(model: Model)") + src[src.index("local function untrack(model: Model)"):].index("table.remove(tracked, i)"))


if __name__ == "__main__":
    unittest.main()
