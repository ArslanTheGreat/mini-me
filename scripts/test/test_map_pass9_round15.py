"""Pass 9 round 15: Claim.start ignores a second start."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "Claim.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass9Round15(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.start = self.raw[self.raw.index("function Claim.start()"):]

    def test_start_has_a_guard_before_building_plots(self) -> None:
        self.assertIn("local started = false", self.raw)
        self.assertIn("if started then\n\t\treturn\n\tend\n\tstarted = true", self.start)
        self.assertLess(self.start.index("if started then"), self.start.index("store = nil"))
        self.assertLess(self.raw.index("local started = false"), self.raw.index("function Claim.start()"))

    def test_guard_keeps_the_pass8_and_pass2_setup_order(self) -> None:
        self.assertIn("plots = {}", self.start)
        self.assertIn("byPlayer = {}", self.start)
        self.assertLess(self.start.index("plots = {}"), self.start.index("Claim.restorePlots()"))
        self.assertLess(self.start.index("Claim.restorePlots()"), self.start.index("Players.PlayerAdded:Connect(function(player)"))
        self.assertIn("Players.PlayerRemoving:Connect(function(player)", self.start)

    def test_start_does_not_destroy_the_holder_before_the_guard(self) -> None:
        guard = self.start[self.start.index("if started then"):self.start.index("started = true")]
        self.assertIn("return", guard)
        self.assertLess(self.start.index("started = true"), self.start.index('holder = workspace:FindFirstChild("ClaimPlots")'))
        self.assertEqual(1, self.start.count('holder = workspace:FindFirstChild("ClaimPlots")'))


if __name__ == "__main__":
    unittest.main()
