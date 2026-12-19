"""Map audit pass 36 round 18: GradeLabel.letter rejects bad input before use."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/shared/GradeLabel.luau"
M = ROOT / "projects/hidden-gems/Shared/GradeLabel.luau"


class MapPass36Round18(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            a = s.index('function GradeLabel.letter(number: number): string')
            block = s[a:s.index('return LETTERS[', a) + len('return LETTERS[')]
            guard = 'if type(number) ~= "number" or number ~= number or number == math.huge or number == -math.huge then\n\t\treturn "I"\n\tend'
            self.assertIn(guard, block, str(p))
            self.assertLess(block.index(guard), block.index('return LETTERS['), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
