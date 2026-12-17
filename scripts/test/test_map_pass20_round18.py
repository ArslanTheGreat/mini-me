"""Pass 20 round 18: map OreRevamp trusts node Quality raw, so NaN or a missing grade poisons seam tables."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "Top" / "OreRevamp.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


class MapPass20Round18(unittest.TestCase):
    def setUp(self) -> None:
        self.source = text(MAP)

    def test_quality_is_a_valid_grade_number(self) -> None:
        self.assertIn("local function qualityOf(m)", self.source)
        block = self.source[self.source.index("local function qualityOf(m)"):self.source.index("local function near(player, t)")]
        self.assertIn("local raw = m and m:GetAttribute(\"Quality\")", block)
        self.assertIn("local n = tonumber(raw) or 1", block)
        self.assertIn("if n ~= n or n == math.huge or n == -math.huge then", block)
        self.assertIn('local count = type(Config.gradeNames) == "table" and #Config.gradeNames or 5', block)
        self.assertIn("if n < 1 then", block)
        self.assertIn("elseif n > count then", block)
        self.assertIn("local s={m=m,t=t,q=qualityOf(m)}", self.source)
        self.assertNotIn('q=m:GetAttribute("Quality")', self.source)
        self.assertLess(self.source.index("local function qualityOf(m)"), self.source.index("local s={m=m,t=t,q=qualityOf(m)}"))


if __name__ == "__main__":
    unittest.main()
