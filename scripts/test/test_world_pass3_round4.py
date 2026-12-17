"""World pass 3 round 4: ServerGuard BETA delayed spawn fix must return when the player leaves."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "ServerGuard.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "ServerGuard.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class ServerGuardDelayedFixTest(unittest.TestCase):
    def test_delayed_fix_returns_when_player_or_character_is_gone(self) -> None:
        for path in (BETA, MAP):
            src = read(path)
            start = src.index("task.delay(1, function()")
            block = src[start:start + 260]
            self.assertIn("if not player.Parent or player.Character ~= char then", block, path)
            self.assertIn("return", block, path)
            self.assertNotIn("if player.Parent and player.Character ~= char then", block, path)

    def test_fresh_character_guard_still_loads_character_safely(self) -> None:
        for path in (BETA, MAP):
            src = read(path)
            self.assertIn("pcall(function()", src, path)
            self.assertIn("player:LoadCharacter()", src, path)


if __name__ == "__main__":
    unittest.main()
