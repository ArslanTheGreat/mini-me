"""Map audit pass 39 round 5: GradeLabel.number rejects non-finite number."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/shared/GradeLabel.luau"
M = ROOT / "projects/hidden-gems/Shared/GradeLabel.luau"


class MapPass39Round5(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index('function GradeLabel.number(shown: any): number'):s.index('local text = string.upper', s.index('function GradeLabel.number(shown: any): number'))]
            self.assertIn('if type(shown) == "number" and (shown ~= shown or shown == math.huge or shown == -math.huge) then\n\t\treturn 1\n\tend', block, str(p))
            self.assertLess(block.index('if type(shown) == "number" and (shown ~= shown or shown == math.huge or shown == -math.huge) then\n\t\treturn 1\n\tend'), block.index('return math.clamp(math.floor(shown), 1, #LETTERS)'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
