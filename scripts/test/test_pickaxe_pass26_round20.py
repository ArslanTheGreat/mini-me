"""Pass 26 round 20: ToolOwn.equipped refuses a non-Instance player."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass26Round20Test(unittest.TestCase):
    def test_round_20_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/ToolOwn.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function ToolOwn.equipped(player, id)"):code.index("local equipBusy")]
        for line in ['if typeof(player) ~= "Instance" then', 'return nil']:
            self.assertIn(line, fn)
        guard = fn.index('if typeof(player) ~= "Instance" then')
        self.assertLess(guard, fn.index('local char = player.Character'))
        block = fn[guard:fn.index('local char = player.Character')]
        self.assertIn('return nil', block)


if __name__ == "__main__":
    unittest.main()
