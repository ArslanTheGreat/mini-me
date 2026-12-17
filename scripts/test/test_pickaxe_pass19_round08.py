"""Pass 19 round 8: PickaxeJuice.hitPoints floors fractional pick and hit counts before its rules."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass19Round08Test(unittest.TestCase):
    def test_hit_points_floors_pick_and_hits(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeJuice.hitPoints(pick, hits): number"):code.index("function PickaxeJuice.isRare")]
        rule = "if p >= 2 and h > 0 and h % 3 == 0 then"
        self.assertIn("p = math.floor(p)", fn)
        self.assertIn("h = math.floor(h)", fn)
        self.assertLess(fn.index("p = math.floor(p)"), fn.index(rule))
        self.assertLess(fn.index("h = math.floor(h)"), fn.index(rule))


if __name__ == "__main__":
    unittest.main()
