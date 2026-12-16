"""Pass 1 round 14: MineLife clears swingAt when a player leaves."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MINELIFE = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "MineLife.luau"


class PickaxePass1Round14Test(unittest.TestCase):
    def test_swing_at_cleared_on_player_removing(self) -> None:
        raw = MINELIFE.read_text(encoding="utf-8")
        block = raw[raw.index("Players.PlayerRemoving:Connect(function(player)"):]
        block = block[:block.index("end)") + 4]
        self.assertIn("lastHit[player] = nil", block)
        self.assertIn("swingAt[player] = nil", block)


if __name__ == "__main__":
    unittest.main()
