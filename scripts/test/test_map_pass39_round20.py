"""Map audit pass 39 round 20: Chibi.checkAll skips a girl row without a string id."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/shared/Chibi.luau"
M = ROOT / "projects/hidden-gems/Shared/Chibi.luau"


class MapPass39Round20(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index('function Chibi.checkAll(roster)'):s.index('Chibi.lighten = lighten', s.index('function Chibi.checkAll(roster)'))]
            self.assertIn('if type(girl.id) ~= "string" or girl.id == "" then\n\t\t\tcontinue\n\t\tend', block, str(p))
            self.assertLess(block.index('if type(girl.id) ~= "string" or girl.id == "" then\n\t\t\tcontinue\n\t\tend'), block.index('total = total + 1'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
