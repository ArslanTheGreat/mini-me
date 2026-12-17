"""Pass 5 round 10: PhysicalMining.strike sanitizes a NaN or negative MineStr."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass5Round10Test(unittest.TestCase):
    def test_strike_sanitizes_minestr_attr(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "PhysicalMining.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local hits = seam:GetAttribute(\"MineStr\") or 0"):code.index("local points = 1")]
        self.assertIn('if type(hits) ~= "number" or not (hits >= 0) then', fn)
        self.assertIn("hits = 0", fn)


if __name__ == "__main__":
    unittest.main()
