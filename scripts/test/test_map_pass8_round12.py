"""Pass 8 round 12: HudClient wires the RIDE button pop, not the retired MAP name."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "HudClient.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass8Round12(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.wire = self.raw[self.raw.index("local function wirePops()"):]

    def test_names_use_ride_instead_of_map(self) -> None:
        self.assertIn('local names = { "BAG", "GEMS", "PARTY", "RIDE", "SHOP", "SET" }', self.wire)
        names_line = [line for line in self.wire.splitlines() if "local names =" in line][0]
        self.assertNotIn('"MAP"', names_line)

    def test_pop_loop_matches_the_button_name_or_text(self) -> None:
        self.assertIn("if d:IsA(\"TextButton\") then", self.wire)
        self.assertIn("if d.Name == n or d.Text == n then", self.wire)
        self.assertIn("d:GetAttribute(\"PopWired\")", self.wire)
        self.assertIn("pop(d)", self.wire)

    def test_wire_pops_still_runs_at_boot_and_on_refresh(self) -> None:
        self.assertEqual(1, self.raw.count("\nwirePops()\n"))
        self.assertEqual(1, self.raw.count("\t\twirePops()\n"))


if __name__ == "__main__":
    unittest.main()
