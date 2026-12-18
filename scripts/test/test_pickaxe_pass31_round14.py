"""Pass 31 round 14: PickaxeCarry.releaseUrgencyFor refuses a non-number stage."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass31Round14Test(unittest.TestCase):
    def test_round_14_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        start = code.index("function PickaxeCarry.releaseUrgencyFor(stage): number")
        end = code.index("\nend", start)
        fn = code[start:end]
        guard = 'if type(stage) ~= "number" and type(stage) ~= "string" then'
        self.assertIn(guard, fn)
        self.assertIn("stage = 1", fn)
        read = "local n = tonumber(stage) or 1"
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
