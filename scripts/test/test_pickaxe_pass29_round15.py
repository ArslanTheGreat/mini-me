"""Pass 29 round 15: PickaxeCarry.easeWeight refuses a non-number, non-string weight."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass29Round15Test(unittest.TestCase):
    def test_round_15_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeCarry.easeWeight(weight): number"):code.index("function PickaxeCarry.idleLift")]
        guard = 'if type(weight) ~= "number" and type(weight) ~= "string" then'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("local w = tonumber(weight) or 0"))
        self.assertIn("weight = 0", fn[fn.index(guard):fn.index("local w = tonumber(weight) or 0")])


if __name__ == "__main__":
    unittest.main()
