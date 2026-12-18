"""Pass 39 round 13: ToolOwn.equip refuses a non-string tool id.

New in pass 39: pass 38 guarded a non-Instance player; a non-string id still reached tool lookups and the pcall fallback.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass39Round13Test(unittest.TestCase):
    def test_round_13_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/ToolOwn.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function ToolOwn.equip(player, id): string"):code.index("function ToolOwn.start")]
        guard = 'if type(id) ~= "string" then'
        ret = 'return "no tool"'
        player_guard = 'if typeof(player) ~= "Instance" then'
        busy = "if equipBusy[player] then"
        for line in (player_guard, guard, ret, busy):
            self.assertIn(line, fn)
        self.assertLess(fn.index(player_guard), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(ret))
        self.assertLess(fn.index(ret), fn.index(busy))


if __name__ == "__main__":
    unittest.main()
