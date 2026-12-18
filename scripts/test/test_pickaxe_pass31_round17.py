"""Pass 31 round 17: PickaxeJuiceClient.finiteNumber refuses a non-number value."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass31Round17Test(unittest.TestCase):
    def test_round_17_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        start = code.index("local function finiteNumber(value, fallback: number): number")
        end = code.index("\nend", start)
        fn = code[start:end]
        guard = 'if type(value) ~= "number" and type(value) ~= "string" then'
        self.assertIn(guard, fn)
        self.assertIn("return fallback", fn)
        read = "local n = tonumber(value)"
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
