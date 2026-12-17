"""Pass 15 round 9: SprintBar update passes NaN stamina or seconds into clamp and the fill/label."""

from __future__ import annotations

import math
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "client/SprintBar.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass15Round9(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.update = self.raw[self.raw.index("local function update()"):self.raw.index("RunService.RenderStepped:Connect(update)")]

    def test_stamina_value_is_finite_checked_before_clamp(self) -> None:
        update = self.update
        self.assertIn("if value ~= value or value == math.huge or value == -math.huge then", update)
        self.assertLess(update.index("if value ~= value"), update.index("value = math.clamp(value, 0, 1)"))
        self.assertIn("value = 1", update[update.index("if value ~= value"):update.index("value = math.clamp(value, 0, 1)")])

    def test_seconds_is_finite_checked_before_format(self) -> None:
        update = self.update
        self.assertIn("if seconds ~= seconds or seconds == math.huge or seconds == -math.huge then", update)
        self.assertLess(update.index("if seconds ~= seconds"), update.index("local text = string.format(CONFIG.secondsFormat"))

    def test_sprint_bar_simulation_uses_fallbacks(self) -> None:
        self.assertIn("if seconds ~= seconds or seconds == math.huge or seconds == -math.huge then", self.update)
        max_seconds = 8.0

        def render(stamina, secs):
            value = stamina
            if value is None or math.isnan(value) or math.isinf(value):
                value = 1
            value = max(0.0, min(1.0, value))
            if secs is None:
                secs = value * max_seconds
            if math.isnan(secs) or math.isinf(secs):
                secs = value * max_seconds
            return value, "%.1fs" % max(0.0, min(max_seconds, secs))

        self.assertEqual((1.0, "8.0s"), render(float("nan"), float("nan")))
        self.assertEqual((0.5, "4.0s"), render(0.5, float("inf")))
        self.assertEqual((0.25, "2.0s"), render(0.25, 2.0))


if __name__ == "__main__":
    unittest.main()
