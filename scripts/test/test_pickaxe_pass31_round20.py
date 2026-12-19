"""Pass 31 round 20: PhysicalMining.cracks refuses a non-number stage."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass31Round20Test(unittest.TestCase):
    def test_round_20_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        start = code.index("local function cracks(seam: Model")
        fn = code[start:code.index("local function breakSound", start)]
        guard = 'if type(stage) ~= "number" and type(stage) ~= "string" then'
        self.assertIn(guard, fn)
        self.assertIn("stage = 0", fn)
        read = "local n = tonumber(stage)"
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
