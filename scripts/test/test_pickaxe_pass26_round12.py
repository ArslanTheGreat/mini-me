"""Pass 26 round 12: ToolOwn.sanitize refuses a non-Instance player."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass26Round12Test(unittest.TestCase):
    def test_round_12_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/ToolOwn.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function ToolOwn.sanitize(player)"):code.index("local function findOne")]
        for line in ['if typeof(player) ~= "Instance" then', 'return 0']:
            self.assertIn(line, fn)
        guard = fn.index('if typeof(player) ~= "Instance" then')
        self.assertLess(guard, fn.index('for _, holder in ipairs(holders(player)) do'))
        block = fn[guard:fn.index('for _, holder in ipairs(holders(player)) do')]
        self.assertIn('return 0', block)


if __name__ == "__main__":
    unittest.main()
