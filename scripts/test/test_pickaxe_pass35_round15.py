"""Pass 35 round 15: ToolUse.bandage refuses a non-number MaxHealth before tonumber.

New in pass 35: pass 20 round 3 guarded a bad MaxHealth after tonumber; the raw table or boolean MaxHealth property was still passed to tonumber directly.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass35Round15Test(unittest.TestCase):
    def test_round_15_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/ToolUse.luau").read_text(encoding="utf-8"))
        fn = code[code.index("bandage = function(player, _tool)"):code.index("pickaxe = function(player, _tool)")]
        guard = 'if type(hum.MaxHealth) ~= "number" and type(hum.MaxHealth) ~= "string" then'
        reset = "hum.MaxHealth = 100"
        read = "local maxHealth = tonumber(hum.MaxHealth)"
        self.assertIn(guard, fn)
        self.assertIn(reset, fn)
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(reset))
        self.assertLess(fn.index(reset), fn.index(read))


if __name__ == "__main__":
    unittest.main()
