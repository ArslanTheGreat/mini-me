"""Pass 35 round 13: ToolUse.onUse refuses a non-number Cooldown attribute before tonumber.

New in pass 35: pass 7 round 6 guarded a NaN or non-positive Cooldown after tonumber and pass 10 round 19 capped infinity; the raw table or boolean attribute was still passed to tonumber directly.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass35Round13Test(unittest.TestCase):
    def test_round_13_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/ToolUse.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function onUse(player, id)"):code.index("local started = false")]
        raw = 'local rawCooldown = tool:GetAttribute("Cooldown")'
        guard = 'if type(rawCooldown) ~= "number" and type(rawCooldown) ~= "string" then'
        reset = 'tool:SetAttribute("Cooldown", 1)'
        read = 'local gap = tonumber(tool:GetAttribute("Cooldown")) or 1'
        self.assertIn(raw, fn)
        self.assertIn(guard, fn)
        self.assertIn(reset, fn)
        self.assertIn(read, fn)
        self.assertLess(fn.index(raw), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(reset))
        self.assertLess(fn.index(reset), fn.index(read))


if __name__ == "__main__":
    unittest.main()
