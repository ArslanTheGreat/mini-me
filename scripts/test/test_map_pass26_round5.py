"""Map audit pass 26 round 5: MineAir.dust accepts bad point, tint and amount (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass26Round5(unittest.TestCase):
    def test_dust_point_tint_amount_guard(self) -> None:
        for raw in pair("MineAir"):
            self.assertIn("local function finitePoint(at): boolean", raw)
            block = raw[raw.index("function MineAir.dust("):raw.index("-- a landed pick")]
            self.assertIn("if not finitePoint(at) then", block)
            self.assertIn('if typeof(tint) == "Color3" then', block)
            self.assertIn("local n = if type(amount) == \"number\" and amount == amount and math.abs(amount) ~= math.huge then amount else 10", block)
            self.assertIn("Emit(math.max(1, math.floor(n + 0.5)))", block)
            self.assertNotIn("amount or 10", block)

if __name__ == "__main__":
    unittest.main()
