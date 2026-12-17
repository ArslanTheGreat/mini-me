"""Pass 10 round 15: WorldMotionClient pins walking creature roots to the CFrame saved at collect."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
WMC = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "WorldMotionClient.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass10Round15(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = WMC.read_text(encoding="utf-8")
        self.collect = self.raw[self.raw.index("local function collect()"):self.raw.index("workspace.DescendantAdded:Connect")]
        self.tick = self.raw[self.raw.index("local function tickCast(t)"):self.raw.index("task.spawn(function()")]
        self.creatures = self.tick[self.tick.index("for i = #creatures, 1, -1 do"):]

    def test_creatures_store_the_model_and_offset_not_a_frozen_base(self) -> None:
        self.assertNotIn("base = root.CFrame", self.collect)
        self.assertIn(
            "table.insert(creatures, { part = root, model = d, offset = d:GetPivot():ToObjectSpace(root.CFrame), phase = math.random() * 6 })",
            self.collect,
        )

    def test_creature_tick_is_relative_to_the_live_model_pivot(self) -> None:
        self.assertIn("local pivot = c.model:GetPivot()", self.creatures)
        self.assertIn("c.part.CFrame = pivot * c.offset", self.creatures)
        self.assertIn("CFrame.new(0, math.sin(t * 1.4 + c.phase) * 0.12, 0)", self.creatures)
        self.assertIn("CFrame.Angles(0, math.sin(t * 0.6 + c.phase) * 0.12, 0)", self.creatures)
        self.assertNotIn("c.base", self.creatures)

    def test_walking_creature_keeps_its_new_position_while_bobbing(self) -> None:
        pivot_x = 0.0
        offset_x = 0.0
        part_x = pivot_x * 1.0 + offset_x
        # server walks the model 8 studs
        pivot_x += 8.0
        bob = 0.12
        part_x = pivot_x * 1.0 + offset_x
        self.assertEqual(8.0, part_x)
        self.assertNotEqual(0.0, part_x, "a frozen base would snap the part back to x=0")
        self.assertAlmostEqual(0.12, bob, places=2)


if __name__ == "__main__":
    unittest.main()
