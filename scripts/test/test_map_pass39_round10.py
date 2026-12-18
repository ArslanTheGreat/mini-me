"""Map audit pass 39 round 10: Claim.setLine rejects bad sign, index or text."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/Claim.luau"
M = ROOT / "projects/hidden-gems/Server/Claim.luau"


class MapPass39Round10(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index('local function setLine(signBoard, index: number, text: string, colour: Color3?)'):s.index('-- ---------------------------------------------------------------- where the plots go', s.index('local function setLine(signBoard, index: number, text: string, colour: Color3?)'))]
            self.assertIn('if typeof(signBoard) ~= "Instance" or type(index) ~= "number" or index ~= index or math.abs(index) == math.huge or type(text) ~= "string" then\n\t\treturn\n\tend', block, str(p))
            self.assertLess(block.index('if typeof(signBoard) ~= "Instance" or type(index) ~= "number" or index ~= index or math.abs(index) == math.huge or type(text) ~= "string" then\n\t\treturn\n\tend'), block.index('for _, d in ipairs(signBoard:GetDescendants()) do'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
