"""Pass 29 round 3: PickaxeJuice.hitPoints refuses non-number picks and normalizes non-finite counts."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass29Round03Test(unittest.TestCase):
    def test_round_03_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeJuice.hitPoints(pick, hits): number"):code.index("function PickaxeJuice.isRare")]
        self.assertIn('if type(pick) ~= "number" and type(pick) ~= "string" then', fn)
        self.assertIn('if type(hits) ~= "number" and type(hits) ~= "string" then', fn)
        self.assertIn("if p ~= p or math.abs(p) == math.huge then", fn)
        self.assertIn("if h ~= h or math.abs(h) == math.huge then", fn)
        self.assertLess(fn.index("if type(pick) ~="), fn.index("local p = tonumber(pick)"))
        self.assertLess(fn.index("if p ~= p or math.abs(p) == math.huge then"), fn.index("p = math.floor(p)"))
        self.assertLess(fn.index("if h ~= h or math.abs(h) == math.huge then"), fn.index("h = math.floor(h)"))


if __name__ == "__main__":
    unittest.main()
