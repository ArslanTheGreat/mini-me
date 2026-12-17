"""Pass 17 round 1: PickaxeHit.powerOf rejects an infinite power or requirement."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass17Round01Test(unittest.TestCase):
    def test_power_of_rejects_infinite(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeHit.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeHit.powerOf(value: any): number"):code.index("function PickaxeHit.inRange(distance: any, facing: any, reach: any?): boolean")]
        guard = "if n == math.huge or n == -math.huge then"
        self.assertIn(guard, fn)
        block = fn[fn.index(guard):]
        self.assertIn("return 1", block)
        self.assertLess(fn.index("if not n or not (n >= 1) then"), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index("return math.floor(n)"))


if __name__ == "__main__":
    unittest.main()
