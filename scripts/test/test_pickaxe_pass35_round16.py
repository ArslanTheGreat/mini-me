"""Pass 35 round 16: MineLife.hitCreature refuses a non-number HG_RootUntil attribute before tonumber.

New in pass 35: pass 6 round 12, pass 18 round 14 and pass 23 round 13 guarded a non-number, NaN or infinite root timer after tonumber; the raw table or boolean attribute was still passed to tonumber directly.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass35Round16Test(unittest.TestCase):
    def test_round_16_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MineLife.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function hitCreature(index: number"):code.index("local function loopCritter")]
        raw = 'local rawRootUntil = c.model:GetAttribute("HG_RootUntil")'
        guard = 'if type(rawRootUntil) ~= "number" and type(rawRootUntil) ~= "string" then'
        reset = 'c.model:SetAttribute("HG_RootUntil", 0)'
        read = 'local rootedUntil = tonumber(c.model:GetAttribute("HG_RootUntil")) or 0'
        self.assertIn(raw, fn)
        self.assertIn(guard, fn)
        self.assertIn(reset, fn)
        self.assertIn(read, fn)
        self.assertLess(fn.index(raw), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(reset))
        self.assertLess(fn.index(reset), fn.index(read))


if __name__ == "__main__":
    unittest.main()
