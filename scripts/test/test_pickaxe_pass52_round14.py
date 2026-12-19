"""Pass 52 round 14: Tools.build refuses a non-table tier parts row."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass52Round14Test(unittest.TestCase):
    def test_round_14(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/Tools.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function Tools.build(id, tier)"):code.index("function Tools.describe(id, tier)")]
        parts = "local parts = shape.tiers[tierName]"
        guard = 'if type(parts) ~= "table" then'
        noparts = 'print(string.format("[Tools] no parts for tool: %s", tostring(id)))'
        ret = "return nil"
        tool = 'local tool = Instance.new("Tool")'
        for s in (parts, guard, noparts, ret, tool):
            self.assertIn(s, fn)
        self.assertLess(fn.index(parts), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(noparts))
        self.assertLess(fn.index(noparts), fn.index(ret, fn.index(noparts)))
        self.assertLess(fn.index(ret, fn.index(guard)), fn.index(tool))


if __name__ == "__main__":
    unittest.main()
