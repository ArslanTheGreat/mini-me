"""Pass 6 round 10: MineLife PlayerRemoving destroys a leaving player's assist model."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass6Round10Test(unittest.TestCase):
    def test_player_removing_cleans_assist(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "MineLife.luau").read_text(encoding="utf-8"))
        block = code[code.index("Players.PlayerRemoving:Connect(function(player)"):]
        self.assertIn("local assist = assists[player]", block)
        self.assertIn("assists[player] = nil", block)
        self.assertIn("assist:Destroy()", block)


if __name__ == "__main__":
    unittest.main()
