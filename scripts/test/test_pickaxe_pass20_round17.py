"""Pass 20 round 17: MineLife.hurt refuses a non-number, NaN or infinite Health body."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass20Round17Test(unittest.TestCase):
    def test_hurt_refuses_invalid_health_body(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MineLife.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function hurt(player: Player, amount: number, from: Vector3)"):code.index("local function resetVitals(player: Player)")]
        old = 'if hum and type(hum.Health) == "number" and hum.Health <= 0 then return end'
        guard = 'if hum and (type(hum.Health) ~= "number" or hum.Health ~= hum.Health or math.abs(hum.Health) == math.huge) then return end'
        self.assertIn(old, fn)
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index(old))
        self.assertLess(fn.index(old), fn.index("if type(amount) ~= \"number\" or not (amount > 0) then return end"))


if __name__ == "__main__":
    unittest.main()
