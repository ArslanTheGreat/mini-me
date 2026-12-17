"""Pass 11 round 2: PickaxeJuice.hitPoints rejects an infinite pick."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass11Round02Test(unittest.TestCase):
    def test_hit_points_rejects_infinite_pick_and_hits(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeJuice.hitPoints(pick, hits): number"):code.rindex("return PickaxeJuice")]
        self.assertIn("if not (p >= 1) or p == math.huge then", fn)
        self.assertIn("p = 1", fn)
        self.assertIn("if not (h >= 0) or h == math.huge then", fn)
        self.assertIn("h = 0", fn)
        self.assertLess(fn.index("if not (p >= 1) or p == math.huge then"), fn.index("if p >= 2 and h > 0 and h % 3 == 0 then"))
        self.assertLess(fn.index("if not (h >= 0) or h == math.huge then"), fn.index("if p >= 2 and h > 0 and h % 3 == 0 then"))


if __name__ == "__main__":
    unittest.main()
