"""Pass 4 round 19: a whitespace-only name falls to the smallest size without measuring blank text."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return ART.read_text(encoding="utf-8")


class CardPass4Round19(unittest.TestCase):
    def test_whitespace_name_floor(self) -> None:
        body = src()
        anchor = 'local safe = string.gsub(tostring(name or ""), "%c+", " ")\n\tif safe == "" then\n\t\treturn CardArt.NAME_MIN\n\tend'
        guard = '\tif not string.find(safe, "%S") then\n\t\treturn CardArt.NAME_MIN\n\tend'
        self.assertIn(anchor, body)
        self.assertIn(anchor + "\n" + guard, body)
        self.assertLess(body.index(anchor + "\n" + guard), body.index("local ok, size = pcall(function()"))
        self.assertEqual(body.count('if not string.find(safe, "%S") then'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
