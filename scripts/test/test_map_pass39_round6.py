"""Map audit pass 39 round 6: GradeLabel.of rejects non-finite grade number."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/shared/GradeLabel.luau"
M = ROOT / "projects/hidden-gems/Shared/GradeLabel.luau"


class MapPass39Round6(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index('function GradeLabel.of(core: any): string'):s.index('-- Pass 146:', s.index('function GradeLabel.of(core: any): string'))]
            self.assertIn('if type(number) == "number" and (number ~= number or number == math.huge or number == -math.huge) then\n\t\treturn "I"\n\tend', block, str(p))
            self.assertLess(block.index('if type(number) == "number" and (number ~= number or number == math.huge or number == -math.huge) then\n\t\treturn "I"\n\tend'), block.index('return tostring(math.floor(number))'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
