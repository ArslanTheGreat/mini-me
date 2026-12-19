"""Pass 39 round 14: OreNodes.letter refuses an empty LETTERS list.

New in pass 39: pass 38 guarded a non-table LETTERS list; an empty table still became a zero modulus.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass39Round14Test(unittest.TestCase):
    def test_round_14_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/OreNodes.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function OreNodes.letter"):code.index("function OreNodes.folders")]
        type_guard = 'if type(letters) ~= "table" then'
        guard = "if #letters < 1 then"
        ret = 'return "I"'
        use = "local at = "
        for line in (type_guard, guard, ret, use):
            self.assertIn(line, fn)
        self.assertLess(fn.index(type_guard), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(use))
        self.assertIn(ret, fn[fn.index(guard):fn.index(use)])


if __name__ == "__main__":
    unittest.main()
