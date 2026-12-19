"""Pass 29 round 5: PickaxeHit.powerOf refuses a non-number, non-string value."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass29Round05Test(unittest.TestCase):
    def test_round_05_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeHit.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeHit.powerOf(value: any): number"):code.index("function PickaxeHit.inRange")]
        guard = 'if type(value) ~= "number" and type(value) ~= "string" then'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("local n = tonumber(value)"))
        self.assertIn("value = 1", fn[fn.index(guard):fn.index("local n = tonumber(value)")])


if __name__ == "__main__":
    unittest.main()
