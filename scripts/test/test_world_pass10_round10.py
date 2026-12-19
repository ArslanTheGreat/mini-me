"""World pass 10 round 10: VillageSnipeHud Count attribute sanitizes non-finite values.

Fresh fault: the Soon and Count attribute handlers read tonumber(attribute) or 0 straight into
math.floor and tostring, so an infinite Count printed "inf" on the bottom-row button and marked
the icon hidden.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "VillageSnipeHud.luau"
M = ROOT / "projects" / "hidden-gems" / "Client" / "VillageSnipeHud.luau"


class T(unittest.TestCase):
    def test_count_attribute_is_finite_before_floor_and_text(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn("local function countOf(btn)", s, str(p))
            helper = s[s.index("local function countOf(btn)"):s.index("for i, name in ipairs(BUTTONS) do")]
            self.assertIn("if raw ~= raw or raw == math.huge or raw == -math.huge then", helper, str(p))
            self.assertIn("return math.floor(raw)", helper, str(p))
            self.assertIn("local n = countOf(btn)", s, str(p))
            self.assertNotIn('local n = tonumber(btn:GetAttribute("Count")) or 0', s, str(p))
            self.assertNotIn('count.Text = if n > 0 then tostring(math.floor(n)) else ""', s, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
