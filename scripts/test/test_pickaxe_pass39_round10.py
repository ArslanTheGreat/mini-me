"""Pass 39 round 10: PhysicalMining.report refuses a non-Instance seam.

New in pass 39: a non-Instance seam was read for attributes and its name instead of falling back to the tier table.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass39Round10Test(unittest.TestCase):
    def test_round_10_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PhysicalMining.report(seam: Model?): string"):code.index('return "hits by tier: "')]
        guard = 'if seam and typeof(seam) ~= "Instance" then'
        reset = "seam = nil"
        self.assertIn(guard, fn)
        self.assertIn(reset, fn)
        self.assertLess(fn.index(guard), fn.index(reset))
        self.assertLess(fn.index(reset), fn.index("if seam then"))
        self.assertLess(fn.index(guard), fn.index('seam:GetAttribute("MineStr")'))


if __name__ == "__main__":
    unittest.main()
