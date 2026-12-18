"""Pass 52 round 05: PickaxeClip.describePattern skips a non-table strike row."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass52Round05Test(unittest.TestCase):
    def test_round_05(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeClip.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeClip.describePattern"):code.index("local PATTERN_EPS =")]
        loop = "for _, row in ipairs(PickaxeClip.STRIKES) do"
        guard = 'if type(row) ~= "table" then'
        skip = "continue"
        use = "parts[#parts + 1] = string.format("
        for s in (loop, guard, skip, use):
            self.assertIn(s, fn)
        self.assertLess(fn.index(loop), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(skip))
        self.assertLess(fn.index(skip), fn.index(use))


if __name__ == "__main__":
    unittest.main()
