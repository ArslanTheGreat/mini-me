"""Pass 20 round 4: MineLife.hitCreature rejects an infinite hit amount."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass20Round04Test(unittest.TestCase):
    def test_hit_creature_rejects_infinite_amount(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MineLife.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function hitCreature(index: number, amount: number, player: Player?, by: string)"):code.index("\n\tc.hitAt = os.clock()")]
        old = 'if type(amount) ~= "number" or not (amount > 0) then'
        guard = "if amount == math.huge then"
        for line in (old, guard, "amount = 8"):
            self.assertIn(line, fn)
        self.assertLess(fn.index(old), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index("c.hp -= amount"))
        block = fn[fn.index(guard):fn.index("c.hp -= amount")]
        self.assertIn("amount = 8", block)


if __name__ == "__main__":
    unittest.main()
