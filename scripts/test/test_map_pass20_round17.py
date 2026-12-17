"""Pass 20 round 17: map HG_TravelDoors uses Warp.CooldownSeconds raw, so NaN spams and infinity blocks travel."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "Top" / "HG_TravelDoors.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


class MapPass20Round17(unittest.TestCase):
    def setUp(self) -> None:
        self.source = text(MAP)

    def test_cooldown_is_sanitized_before_cfg(self) -> None:
        self.assertIn("local function cooldownSeconds(value)", self.source)
        helper = self.source[self.source.index("local function cooldownSeconds(value)"):self.source.index("local Cfg = {")]
        self.assertIn("local n = tonumber(value)", helper)
        self.assertIn("if n == nil or n ~= n or n == math.huge or n == -math.huge or n <= 0 then", helper)
        self.assertIn("return 8", helper)
        self.assertIn("cooldown = cooldownSeconds(Warp.CooldownSeconds),", self.source)
        self.assertLess(self.source.index("local function cooldownSeconds(value)"), self.source.index("local Cfg = {"))
        self.assertNotIn("cooldown = Warp.CooldownSeconds,", self.source)

    def test_travel_still_checks_the_cooldown(self) -> None:
        self.assertIn("if lastTry[player] and now - lastTry[player] < Cfg.cooldown then return end", self.source)


if __name__ == "__main__":
    unittest.main()
