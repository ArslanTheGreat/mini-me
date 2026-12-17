"""Pass 5 round 9: PhysicalMining.strike sanitizes a NaN or negative Hits count."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass5Round09Test(unittest.TestCase):
    def test_strike_sanitizes_hits_attr(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "PhysicalMining.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local needed = seam:GetAttribute(\"Hits\") or 4"):code.index("local hits = seam:GetAttribute(\"MineStr\")")]
        self.assertIn('if type(needed) ~= "number" or not (needed >= 1) then', fn)
        self.assertIn("needed = 4", fn)


if __name__ == "__main__":
    unittest.main()
