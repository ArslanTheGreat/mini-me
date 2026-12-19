"""Pass 35 round 14: ToolUse.bandage refuses a non-number Health before tonumber.

New in pass 35: pass 20 round 3 guarded a non-number, NaN or infinite Health after tonumber; the raw table or boolean Health property was still passed to tonumber directly.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass35Round14Test(unittest.TestCase):
    def test_round_14_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/ToolUse.luau").read_text(encoding="utf-8"))
        fn = code[code.index("bandage = function(player, _tool)"):code.index("pickaxe = function(player, _tool)")]
        guard = 'if type(hum.Health) ~= "number" and type(hum.Health) ~= "string" then'
        read = "local hp = tonumber(hum.Health)"
        self.assertIn(guard, fn)
        self.assertIn("bad health, nothing healed", fn[fn.index(guard):])
        self.assertIn("return false", fn[fn.index(guard):])
        self.assertIn(read, fn)
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
