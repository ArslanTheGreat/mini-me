"""Map audit pass 28 round 4: Guide.giveStarter reads Parent on a non-Instance player (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass28Round4(unittest.TestCase):
    def test_give_starter_player_guard(self) -> None:
        for raw in pair("Guide"):
            block = raw[raw.index("function Guide.giveStarter(player)"):raw.index("for _ = 1, 20 do")]
            self.assertIn('if typeof(player) ~= "Instance" then', block)
            self.assertLess(block.index('if typeof(player) ~= "Instance" then'), block.index("local gemkinConfig"))
            self.assertIn("return false\n\tend", block)


if __name__ == "__main__":
    unittest.main()
