"""Pass 6 round 20: PhysicalMining.strike sanitizes a NaN or negative Pick requirement."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass6Round20Test(unittest.TestCase):
    def test_strike_sanitizes_pick_requirement(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "PhysicalMining.luau").read_text(encoding="utf-8"))
        fn = code[code.index('local need = tonumber(seam:GetAttribute("Pick")) or 1'):code.index("need = math.max(1, math.floor(need))")]
        self.assertIn('if type(need) ~= "number" or not (need >= 1) then', fn)
        self.assertIn("need = 1", fn)


if __name__ == "__main__":
    unittest.main()
