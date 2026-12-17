"""Pass 20 round 14: DayCycle heartbeat treats a NaN or infinite HG_HoldHour as a hold and freezes the clock."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "DayCycle.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "DayCycle.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass20Round14(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)

    def test_heartbeat_ignores_nonfinite_hold(self) -> None:
        for source in (self.beta, self.map):
            block = source[source.index("connection = RunService.Heartbeat:Connect(function()"):source.index("hourNow = (hourNow + steps * HOURS_PER_STEP) % 24")]
            self.assertIn("local held = tonumber(workspace:GetAttribute(DayCycle.HOLD_ATTRIBUTE))", block)
            self.assertIn("if held ~= nil and (held ~= held or held == math.huge or held == -math.huge) then", block)
            self.assertIn("held = nil", block)
            self.assertIn("if held then", block)
            self.assertLess(block.index("local held = tonumber(workspace:GetAttribute(DayCycle.HOLD_ATTRIBUTE))"), block.index("if held then"))
            self.assertLess(block.index("held = nil"), block.index("if held then"))
            self.assertIn("DayCycle.preset(hour)", source)

    def test_map_copy_matches(self) -> None:
        self.assertEqual(self.map, self.beta)


if __name__ == "__main__":
    unittest.main()
