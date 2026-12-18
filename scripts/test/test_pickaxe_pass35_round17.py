"""Pass 35 round 17: MineLife.loopCritter refuses a non-number HG_RootSlowUntil attribute before tonumber.

New in pass 35: pass 22 round 8 guarded a non-finite slow timer after tonumber; the raw table or boolean attribute was still passed to tonumber directly.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass35Round17Test(unittest.TestCase):
    def test_round_17_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MineLife.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function loopCritter"):code.index("local function tierPoints")]
        raw = 'local rawSlowUntil = creature.model:GetAttribute("HG_RootSlowUntil")'
        guard = 'if type(rawSlowUntil) ~= "number" and type(rawSlowUntil) ~= "string" then'
        reset = 'creature.model:SetAttribute("HG_RootSlowUntil", 0)'
        read = 'local slowUntil = tonumber(creature.model:GetAttribute("HG_RootSlowUntil")) or 0'
        self.assertIn(raw, fn)
        self.assertIn(guard, fn)
        self.assertIn(reset, fn)
        self.assertIn(read, fn)
        self.assertLess(fn.index(raw), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(reset))
        self.assertLess(fn.index(reset), fn.index(read))


if __name__ == "__main__":
    unittest.main()
