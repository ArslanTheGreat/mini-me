"""Pass 28 round 7: Tools.describe refuses a non-string id."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass28Round07Test(unittest.TestCase):
    def test_round_07_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/Tools.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function Tools.describe(id, tier)"):code.index("return Tools")]
        guard = 'if type(id) ~= "string" then'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("local shape = SHAPE[id]"))
        block = fn[fn.index(guard):fn.index("local shape = SHAPE[id]")]
        self.assertIn("unknown tool", block)


if __name__ == "__main__":
    unittest.main()
