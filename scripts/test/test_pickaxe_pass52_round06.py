"""Pass 52 round 06: PickaxeClip.strike refuses a non-table strike row."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass52Round06Test(unittest.TestCase):
    def test_round_06(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeClip.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeClip.strike(stage: number)"):code.index("function PickaxeClip.nextStage")]
        row = "local row = PickaxeClip.STRIKES[n]"
        guard = 'if type(row) ~= "table" then'
        nil = "return nil, n"
        ret = "return PickaxeClip.STRIKES[n], n"
        for s in (row, guard, nil, ret):
            self.assertIn(s, fn)
        self.assertLess(fn.index(row), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(nil))
        self.assertLess(fn.index(nil), fn.index(ret))


if __name__ == "__main__":
    unittest.main()
