"""Map audit pass 29 round 2: Hoverboard.equip trusts a non-Instance player and Character (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass29Round2(unittest.TestCase):
    def test_equip_player_and_char_guard(self) -> None:
        for raw in pair("Hoverboard"):
            block = raw[raw.index("function Board.equip(player)"):raw.index("function Board.unequip(player)")]
            self.assertIn('if typeof(player) ~= "Instance" then', block)
            self.assertIn('if typeof(c) ~= "Instance" then', block)
            self.assertLess(block.index('if typeof(player) ~= "Instance" then'), block.index("player.Character"), block)
            self.assertLess(block.index('if typeof(c) ~= "Instance" then'), block.index('c:FindFirstChild("HumanoidRootPart")'), block)

if __name__ == "__main__":
    unittest.main()
