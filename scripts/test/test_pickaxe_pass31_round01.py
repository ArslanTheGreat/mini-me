"""Pass 31 round 01: PickaxeJuice.linger refuses non-number CONFIG values."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass31Round01Test(unittest.TestCase):
    def test_round_01_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeJuice.linger(name: string, fallback: number): number"):code.index("local function sparkCount(): number")]
        guard = 'if type(raw) ~= "number" and type(raw) ~= "string" then'
        self.assertIn("local raw = PickaxeJuice.CONFIG[name]", fn)
        self.assertIn(guard, fn)
        self.assertIn("local value = tonumber(PickaxeJuice.CONFIG[name])", fn)
        self.assertLess(fn.index("local raw = PickaxeJuice.CONFIG[name]"), fn.index("local value = tonumber(PickaxeJuice.CONFIG[name])"))
        self.assertLess(fn.index(guard), fn.index("local value = tonumber(PickaxeJuice.CONFIG[name])"))


if __name__ == "__main__":
    unittest.main()
