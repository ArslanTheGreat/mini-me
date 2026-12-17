"""Pass 7 round 7: PhysicalMining.strike clears lastSwing when the body changes."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass7Round07Test(unittest.TestCase):
    def test_strike_resets_swing_on_new_body(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "PhysicalMining.luau").read_text(encoding="utf-8"))
        self.assertIn("local lastChar = {}", code)
        strike = code[code.index("function PhysicalMining.strike(player: Player, dir: Vector3?)"):code.index("local aim = dir")]
        self.assertIn("local bodyChar = player.Character", strike)
        self.assertIn("if lastChar[player] ~= bodyChar then", strike)
        self.assertIn("lastChar[player] = bodyChar", strike)
        self.assertIn("lastSwing[player] = nil", strike)
        self.assertLess(strike.index("if lastChar[player] ~= bodyChar then"), strike.index("local last = lastSwing[player]"))
        self.assertIn("if last and now - last < tool.gap then", strike)
        self.assertIn("local since = now - last", strike)
        leave = code[code.index("Players.PlayerRemoving:Connect(function(leaving)"):]
        leave = leave[:leave.index("end)") + 4]
        self.assertIn("lastChar[leaving] = nil", leave)
        self.assertIn("lastSwing[leaving] = nil", leave)


if __name__ == "__main__":
    unittest.main()
