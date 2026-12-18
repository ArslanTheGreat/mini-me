"""Map audit pass 29 round 3: Hoverboard.unequip reads Character on a non-Instance player (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass29Round3(unittest.TestCase):
    def test_unequip_player_guard(self) -> None:
        for raw in pair("Hoverboard"):
            block = raw[raw.index("function Board.unequip(player)"):raw.index("function Board.toggle(player)")]
            self.assertIn('if typeof(player) ~= "Instance" then', block)
            self.assertLess(block.index('if typeof(player) ~= "Instance" then'), block.index("player.Character"), block)

if __name__ == "__main__":
    unittest.main()
