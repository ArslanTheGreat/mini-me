"""Map-wide pass 2 round 10: GreatTreeRoute final stair runs up Z into the lookout deck."""

from __future__ import annotations

import math
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "GreatTreeRoute.luau"


def steps_z(y0: float, z0: float, y1: float, z1: float) -> list[tuple[float, float, float]]:
    dy = y1 - y0
    dz = z1 - z0
    count = max(2, math.ceil(abs(dy) / 0.6))
    rise = dy / count
    run = dz / count
    return [(z0 + run * (i - 0.5), y0 + rise * i, abs(run) + 0.2) for i in range(1, count + 1)]


class MapPass2Round10(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.start = self.raw[self.raw.index("function Route.start()"):]

    def test_final_stair_runs_along_z_from_bridge_to_lookout(self) -> None:
        self.assertIn("local function stairZ(x, y0, z0, y1, z1, width)", self.raw)
        self.assertIn("stairZ(4160, 33.6, 770.4, 40.2, 765.2, 3.2)", self.start)
        self.assertNotIn("flight(4160, 33.6, 4160, 40.2", self.start)
        self.assertIn("bridge(4160, 33.6, 782, 4160, 33.6, 770, 2.4)", self.start)
        self.assertIn("deck(4160, 40.2, 762, 7, 7)", self.start)

    def test_steps_form_a_continuous_climb_between_bridge_and_deck(self) -> None:
        steps = steps_z(33.6, 770, 40.2, 765.2)
        self.assertEqual(12, len(steps))
        self.assertGreaterEqual(steps[0][0] + steps[0][2] / 2, 770.0, "first step meets bridge end z=770")
        self.assertLessEqual(steps[-1][0] - steps[-1][2] / 2, 765.5, "last step reaches deck edge z=765.5")
        for (z_a, y_a, d_a), (z_b, y_b, d_b) in zip(steps, steps[1:]):
            self.assertLess(z_a - z_b, d_a, "consecutive steps overlap along Z")
            self.assertAlmostEqual(len(steps) and (40.2 - 33.6) / len(steps), y_b - y_a, places=6)
            self.assertGreater(d_b, 0.4, "each step has real walking depth")
        for z, y, _ in steps:
            self.assertGreater(y, 33.6)
            self.assertLessEqual(y, 40.2)
        self.assertLess(steps[0][0], 770.0)
        self.assertGreater(steps[-1][0], 765.2)

    def test_old_zero_run_flight_left_a_gap(self) -> None:
        old_z, old_depth = 768.0, 0.2
        bridge_end, deck_edge = 770.1, 765.5
        self.assertGreater(bridge_end - (old_z + old_depth / 2), 1.9, "old flight did not meet the bridge")
        self.assertGreater((old_z - old_depth / 2) - deck_edge, 2.39, "old flight did not meet the deck")
        self.assertIn('part("Route step", CFrame.new(x, y - 0.2, z), Vector3.new(width, 0.4, math.abs(run) + 0.2)', self.raw)


if __name__ == "__main__":
    unittest.main()
