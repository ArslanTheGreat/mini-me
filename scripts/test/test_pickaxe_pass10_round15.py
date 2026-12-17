"""Pass 10 round 15: PhysicalMining.strike floors fractional Hits and MineStr values."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass10Round15Test(unittest.TestCase):
    def test_strike_floors_fractional_hit_counts(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        fn = code[code.index('local needed = seam:GetAttribute("Hits") or 4'):code.index('seam:SetAttribute("MineStr", hits)')]
        self.assertIn("needed = math.floor(needed)", fn)
        self.assertIn("hits = math.floor(hits)", fn)
        self.assertLess(fn.index("needed = math.floor(needed)"), fn.index('local hits = seam:GetAttribute("MineStr")'))
        self.assertLess(fn.index("hits = math.floor(hits)"), fn.index("hits += 1"))
        self.assertIn('if type(hits) ~= "number" or not (hits >= 0) then', fn)
        self.assertIn("hits = 0", fn)


if __name__ == "__main__":
    unittest.main()
