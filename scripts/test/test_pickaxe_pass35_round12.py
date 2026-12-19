"""Pass 35 round 12: PickaxeCarry.rhythmFor refuses a non-number RHYTHM_RELEASE entry before tonumber.

New in pass 35: pass 29 round 14 guarded the raw stage argument; a table or boolean RHYTHM_RELEASE row value still reached tonumber directly.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass35Round12Test(unittest.TestCase):
    def test_round_12_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeCarry.rhythmFor"):code.index("function PickaxeCarry.returnRhythmFor")]
        raw = "local raw = if type(rows) == \"table\" then rows[n] else nil"
        guard = 'if type(raw) ~= "number" and type(raw) ~= "string" then'
        reset = "raw = nil"
        read = "local value = if raw ~= nil then tonumber(raw) else 1.0"
        self.assertIn(raw, fn)
        self.assertIn(guard, fn)
        self.assertIn(reset, fn)
        self.assertIn(read, fn)
        self.assertLess(fn.index(raw), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(reset))
        self.assertLess(fn.index(reset), fn.index(read))


if __name__ == "__main__":
    unittest.main()
