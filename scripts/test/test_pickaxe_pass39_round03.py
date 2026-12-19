"""Pass 39 round 3: MineLife.loopCritter refuses a non-number HG_RootUntil.

New in pass 39: the slow timer was guarded in pass 35 and bat bites in pass 38; the loopCritter raw root timer was still passed to tonumber.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass39Round03Test(unittest.TestCase):
    def test_round_03_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MineLife.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function loopCritter"):code.index("local function tierPoints")]
        raw = 'local rawRootUntil = creature.model:GetAttribute("HG_RootUntil")'
        guard = 'if type(rawRootUntil) ~= "number" and type(rawRootUntil) ~= "string" then'
        clear = 'creature.model:SetAttribute("HG_RootUntil", nil)'
        read = 'local rootUntil = tonumber(creature.model:GetAttribute("HG_RootUntil")) or 0'
        for line in (raw, guard, clear, read):
            self.assertIn(line, fn)
        self.assertLess(fn.index(raw), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(clear))
        self.assertLess(fn.index(clear), fn.index(read))


if __name__ == "__main__":
    unittest.main()
