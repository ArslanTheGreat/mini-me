"""Pass 19 round 17: map HG_Warp trusts a NaN, infinite or non-positive CooldownSeconds."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
WARP = ROOT / "projects" / "hidden-gems" / "Server" / "Top" / "HG_Warp.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


class MapPass19Round17(unittest.TestCase):
    def setUp(self) -> None:
        self.source = text(WARP)

    def test_cooldown_seconds_is_finite_and_positive(self) -> None:
        block = self.source[self.source.index("local function cooldownSeconds()"):self.source.index("local function tell(player, text)")]
        self.assertIn("local n = warp and tonumber(warp.CooldownSeconds)", block)
        self.assertIn("if n and n == n and n ~= math.huge and n ~= -math.huge and n > 0 then", block)
        self.assertIn("return n", block)
        self.assertIn("return 8", block)


if __name__ == "__main__":
    unittest.main()
