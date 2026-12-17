"""Pass 20 round 5: MineLife.hurt rejects an infinite hit amount."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass20Round05Test(unittest.TestCase):
    def test_hurt_rejects_infinite_amount(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MineLife.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function hurt(player: Player, amount: number, from: Vector3)"):code.index('player:SetAttribute("Mine_Health", hp)')]
        old = 'if type(amount) ~= "number" or not (amount > 0) then return end'
        guard = "if amount == math.huge then return end"
        self.assertIn(old, fn)
        self.assertIn(guard, fn)
        self.assertLess(fn.index(old), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index("local hp = math.max(10, healthOf(player) - amount)"))


if __name__ == "__main__":
    unittest.main()
