"""Map audit pass 26 round 6: MineAir.hit and settle accept bad point and tint (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass26Round6(unittest.TestCase):
    def test_hit_settle_guard(self) -> None:
        for raw in pair("MineAir"):
            hit = raw[raw.index("function MineAir.hit("):raw.index("function MineAir.settle(")]
            settle = raw[raw.index("function MineAir.settle("):raw.index("function MineAir.hum(")]
            for block in (hit, settle):
                self.assertIn("if not finitePoint(at) then", block)
                self.assertLess(block.index("if not finitePoint(at) then"), block.index("local slot = slotFor()"))
                self.assertIn('if typeof(tint) == "Color3" then', block)
                self.assertNotIn("if tint then", block)

if __name__ == "__main__":
    unittest.main()
