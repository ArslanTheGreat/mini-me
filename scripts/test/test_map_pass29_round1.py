"""Map audit pass 29 round 1: Hoverboard.isOwner reads UserId on a non-Instance player (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass29Round1(unittest.TestCase):
    def test_is_owner_instance_guard(self) -> None:
        for raw in pair("Hoverboard"):
            block = raw[raw.index("function Board.isOwner(player)"):raw.index("local function part(")]
            self.assertIn('if typeof(player) ~= "Instance" then', block)
            self.assertLess(block.index('if typeof(player) ~= "Instance" then'), block.index("player.UserId"), block)

if __name__ == "__main__":
    unittest.main()
