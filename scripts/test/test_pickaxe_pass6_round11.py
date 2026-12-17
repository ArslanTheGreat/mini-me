"""Pass 6 round 11: MineLife.hitCreature sanitizes a NaN or negative amount."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass6Round11Test(unittest.TestCase):
    def test_hit_creature_sanitizes_amount(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "MineLife.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function hitCreature(index: number, amount: number, player: Player?, by: string)"):code.index("c.hp -= amount")]
        self.assertIn('if type(amount) ~= "number" or not (amount > 0) then', fn)
        self.assertIn("amount = 8", fn)


if __name__ == "__main__":
    unittest.main()
