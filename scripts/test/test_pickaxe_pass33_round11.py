"""Pass 33 round 11: PhysicalMining.report clamps a negative or past-end Stage to a real label.

New in pass 33: pass 22 round 11 guarded NaN and infinity and pass 24 round 19 floored fractions; -2 and 9 still printed stage=?."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass33Round11Test(unittest.TestCase):
    def test_round_11_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PhysicalMining.report(seam: Model?): string"):code.index('return "hits by tier: "')]
        floor = "stage = math.floor(stage)"
        self.assertIn("if stage < 0 then", fn)
        self.assertIn("stage = 0", fn[fn.index("if stage < 0 then"):])
        self.assertIn("if stage > #STAGES - 1 then", fn)
        self.assertIn("stage = #STAGES - 1", fn)
        self.assertLess(fn.index(floor), fn.index("if stage < 0 then"))
        self.assertLess(fn.index("if stage > #STAGES - 1 then"), fn.index("STAGES[stage + 1]"))


if __name__ == "__main__":
    unittest.main()
