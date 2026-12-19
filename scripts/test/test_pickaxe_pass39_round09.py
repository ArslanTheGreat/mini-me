"""Pass 39 round 9: PhysicalMining.report refuses a non-number Stage attribute.

New in pass 39: NaN, infinite, fractional and out-of-range Stage were rejected after tonumber; a raw table or boolean still errored inside tonumber.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass39Round09Test(unittest.TestCase):
    def test_round_09_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PhysicalMining.report(seam: Model?): string"):code.index('return "hits by tier: "')]
        raw = 'local rawStage = seam:GetAttribute("Stage")'
        guard = 'if type(rawStage) ~= "number" and type(rawStage) ~= "string" then'
        clear = 'seam:SetAttribute("Stage", nil)'
        read = 'local stage = tonumber(seam:GetAttribute("Stage")) or 0'
        for line in (raw, guard, clear, read):
            self.assertIn(line, fn)
        self.assertLess(fn.index(raw), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(clear))
        self.assertLess(fn.index(clear), fn.index(read))


if __name__ == "__main__":
    unittest.main()
