"""Pass 28 round 1: Mining.fragments refuses a non-string grade name."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass28Round01Test(unittest.TestCase):
    def test_round_01_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/Mining.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function Mining.fragments(gradeName: string)"):code.index("function Mining.gradeName(grade: number)")]
        self.assertIn('if type(gradeName) ~= "string" then', fn)
        guard = fn.index('if type(gradeName) ~= "string" then')
        self.assertLess(guard, fn.index("return Mining.FRAGMENTS[gradeName] or 1"))
        block = fn[guard:fn.index("return Mining.FRAGMENTS[gradeName] or 1")]
        self.assertIn("return 1", block)


if __name__ == "__main__":
    unittest.main()
