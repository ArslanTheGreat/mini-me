"""Pass 6 round 14: MineLife.hurt sanitizes a NaN or negative amount."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass6Round14Test(unittest.TestCase):
    def test_hurt_sanitizes_amount(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "MineLife.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function hurt(player: Player, amount: number, from: Vector3)"):code.index("local hp = math.max(10, healthOf(player) - amount)")]
        self.assertIn('if type(amount) ~= "number" or not (amount > 0) then return end', fn)


if __name__ == "__main__":
    unittest.main()
