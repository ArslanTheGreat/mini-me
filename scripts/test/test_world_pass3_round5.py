"""World pass 3 round 5: ServerGuard BETA must clear death and fix records when a player leaves."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "ServerGuard.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "ServerGuard.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class ServerGuardPlayerRemovingTest(unittest.TestCase):
    def test_player_removing_clears_deaths_and_fixes(self) -> None:
        for path in (BETA, MAP):
            src = read(path)
            start = src.index("function Guard.start()")
            body = src[start:]
            self.assertIn("Players.PlayerRemoving:Connect(function(player)", body, path)
            block = body[body.index("Players.PlayerRemoving:Connect(function(player)"):]
            block = block[:block.index("end)") + 3]
            self.assertIn("deaths[player] = nil", block, path)
            self.assertIn("fixes[player] = nil", block, path)

    def test_leave_cleanup_does_not_use_wrong_table(self) -> None:
        src = read(BETA)
        self.assertNotIn("deaths[player] = 0", src)
        self.assertNotIn("fixes[player] = 0", src)


if __name__ == "__main__":
    unittest.main()
