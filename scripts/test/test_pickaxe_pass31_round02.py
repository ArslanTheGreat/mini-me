"""Pass 31 round 02: PickaxeJuice.sparkCount refuses non-number CONFIG values."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass31Round02Test(unittest.TestCase):
    def test_round_02_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau").read_text(encoding="utf-8"))
        header = "local function sparkCount(): number"
        start = code.index(header)
        fn = code[start:code.index("\nend", start)]
        guard = 'if type(PickaxeJuice.CONFIG.sparkCount) ~= "number" and type(PickaxeJuice.CONFIG.sparkCount) ~= "string" then'
        self.assertIn(guard, fn)
        self.assertIn("PickaxeJuice.CONFIG.sparkCount = nil", fn)
        read = "local n = tonumber(PickaxeJuice.CONFIG.sparkCount)"
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
