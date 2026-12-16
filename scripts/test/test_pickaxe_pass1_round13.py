"""Pass 1 round 13: PhysicalMining clears lastSwing when a player leaves."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MINING = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "PhysicalMining.luau"


class PickaxePass1Round13Test(unittest.TestCase):
    def test_last_swing_cleared_on_player_removing(self) -> None:
        raw = MINING.read_text(encoding="utf-8")
        self.assertIn("Players.PlayerRemoving:Connect(function(leaving)", raw)
        block = raw[raw.index("Players.PlayerRemoving:Connect(function(leaving)"):]
        block = block[:block.index("end)") + 4]
        self.assertIn("lastSwing[leaving] = nil", block)
        self.assertGreaterEqual(raw.count("lastSwing[leaving] = nil"), 1)


if __name__ == "__main__":
    unittest.main()
