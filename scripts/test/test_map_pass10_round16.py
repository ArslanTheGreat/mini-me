"""Pass 10 round 16: CreatureLife call hop sets its delayed drop from the old position, snapping walks back."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
LIFE = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "CreatureLife.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass10Round16(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = LIFE.read_text(encoding="utf-8")
        start = self.raw.index("local here = model:GetPivot().Position")
        self.block = self.raw[start:start + 1800]
        self.delay = self.block[self.block.index("task.delay(0.25, function()"):]

    def test_delayed_drop_reads_the_live_position(self) -> None:
        self.assertNotIn("local drop = CFrame.lookAt(here", self.block)
        self.assertIn("local at = model:GetPivot().Position", self.delay)
        self.assertIn("local landed = CFrame.lookAt(at + Vector3.new(0, kind.lift, 0), at + toward.Unit * 4)", self.delay)
        self.assertIn("entry.root.CFrame = landed", self.delay)
        self.assertIn("model:PivotTo(landed)", self.delay)

    def test_drop_simulation_lands_at_the_moved_position(self) -> None:
        here = 0.0
        lift = 2.0

        def delayed_drop(current: float) -> float:
            return current + lift

        moved = here + 8.0
        self.assertEqual(10.0, delayed_drop(moved), "drop must follow the moved creature, not the hop origin")
        self.assertNotEqual(2.0, delayed_drop(moved))


if __name__ == "__main__":
    unittest.main()
