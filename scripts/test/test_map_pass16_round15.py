"""Pass 16 round 15: Guidance.tick accepts NaN/infinite DUST and PULL attributes, freezing progress and dust earning."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
FILES = [
    ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "Guidance.luau",
    ROOT / "projects" / "hidden-gems" / "Server" / "Guidance.luau",
]


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass16Round15(unittest.TestCase):
    def setUp(self) -> None:
        self.ticks = []
        for path in FILES:
            raw = path.read_text(encoding="utf-8")
            self.ticks.append(raw[raw.index("local function tick()"):raw.index("function Guidance.report(")])

    def test_dust_attribute_is_finite_checked(self) -> None:
        for tick in self.ticks:
            guard = "if type(dust) == \"number\" and dust == dust and dust ~= math.huge and dust ~= -math.huge then"
            self.assertIn(guard, tick)
            self.assertLess(tick.index(guard), tick.index("if dust > s.lastDust then"))
            self.assertLess(tick.index("if dust > s.lastDust then"), tick.index("s.lastDust = dust"))

    def test_pull_attribute_is_finite_checked(self) -> None:
        for tick in self.ticks:
            guard = "if type(pulls) == \"number\" and pulls == pulls and pulls ~= math.huge and pulls ~= -math.huge then"
            self.assertIn(guard, tick)
            self.assertLess(tick.index(guard), tick.index("s.pulls = pulls"))

    def test_non_finite_attributes_do_not_update_state_simulation(self) -> None:
        for tick in self.ticks:
            self.assertIn("dust == dust", tick)
            self.assertIn("pulls == pulls", tick)

        def update(last_dust, earned, dust, pulls, state_pulls):
            if isinstance(dust, float) and (dust != dust or abs(dust) == float("inf")):
                pass
            elif isinstance(dust, int):
                if dust > last_dust:
                    earned += dust - last_dust
                last_dust = dust
            if isinstance(pulls, int):
                state_pulls = pulls
            return last_dust, earned, state_pulls
        self.assertEqual((10, 0, 2), update(10, 0, float("nan"), float("inf"), 2))
        self.assertEqual((25, 15, 5), update(10, 0, 25, 5, 2))


if __name__ == "__main__":
    unittest.main()
