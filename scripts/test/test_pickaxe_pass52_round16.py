"""Pass 52 round 16: Tools.describe refuses a non-table shape.tiers."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass52Round16Test(unittest.TestCase):
    def test_round_16(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/Tools.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function Tools.describe(id, tier)"):code.index("return Tools", code.index("function Tools.describe(id, tier)"))]
        guard = 'if type(shape.tiers) ~= "table" then'
        unknown = 'return "unknown tool " .. tostring(id)'
        tier = 'local tierKey = if type(tier) == "string" then tier else "timber"'
        loop = "for _, spec in ipairs(shape.tiers[tierName]) do"
        for s in (guard, unknown, tier, loop):
            self.assertIn(s, fn)
        self.assertLess(fn.index(guard), fn.index(tier))
        self.assertLess(fn.index(guard), fn.index(loop))


if __name__ == "__main__":
    unittest.main()
