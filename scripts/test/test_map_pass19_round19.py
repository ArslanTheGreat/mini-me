"""Pass 19 round 19: map HG_DeepGate trusts a non-number or non-finite ArriveYaw into math.rad."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
GATE = ROOT / "projects" / "hidden-gems" / "Server" / "Top" / "HG_DeepGate.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


class MapPass19Round19(unittest.TestCase):
    def setUp(self) -> None:
        self.source = text(GATE)

    def test_arrive_yaw_is_sanitized(self) -> None:
        self.assertIn("local function yawOf(gate)", self.source)
        self.assertIn('if type(raw) ~= "number" or raw ~= raw or raw == math.huge or raw == -math.huge then', self.source)
        self.assertIn("return 0", self.source)
        self.assertIn("local yaw = yawOf(target)", self.source)
        self.assertIn("CFrame.Angles(0, math.rad(yaw), 0)", self.source)


if __name__ == "__main__":
    unittest.main()
