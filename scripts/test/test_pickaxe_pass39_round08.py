"""Pass 39 round 8: PhysicalMining.strike refuses a non-number Pick attribute.

New in pass 39: NaN, negative and infinite Pick were rejected after tonumber; a raw table or boolean still errored inside tonumber.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass39Round08Test(unittest.TestCase):
    def test_round_08_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local seam, _score, why, seamFace = nearestSeam(player, aim)"):code.index("local tierPick = math.max(1, math.floor(pick))")]
        raw = 'local rawPick = seam:GetAttribute("Pick")'
        guard = 'if type(rawPick) ~= "number" and type(rawPick) ~= "string" then'
        clear = 'seam:SetAttribute("Pick", nil)'
        read = 'local need = tonumber(seam:GetAttribute("Pick")) or 1'
        for line in (raw, guard, clear, read):
            self.assertIn(line, fn)
        self.assertLess(fn.index(raw), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(clear))
        self.assertLess(fn.index(clear), fn.index(read))


if __name__ == "__main__":
    unittest.main()
