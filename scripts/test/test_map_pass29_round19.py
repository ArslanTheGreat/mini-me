"""Map audit pass 29 round 19: GemkinMine.levelOf accepts infinite level config and yields a NaN level (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass29Round19(unittest.TestCase):
    def test_level_of_finite_config_guard(self) -> None:
        raw = (MAP / "Top" / "GemkinMine.luau").read_text(encoding="utf-8")
        block = raw[raw.index("function GemkinMine.levelOf(p, id)"):raw.index("-- her real stats")]
        self.assertIn("if minLevel == math.huge or minLevel == -math.huge then minLevel = 1 end", block)
        self.assertIn("if maxLevel == math.huge or maxLevel == -math.huge then maxLevel = 100 end", block)
        self.assertIn("if top == math.huge or top == -math.huge then top = 1 end", block)
        self.assertLess(block.index("if minLevel == math.huge"), block.index("local level ="), block)

if __name__ == "__main__":
    unittest.main()
