"""Map audit pass 38 round 5: Chibi.checkAll rejects non-table roster."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/shared/Chibi.luau"
M = ROOT / "projects/hidden-gems/Shared/Chibi.luau"


class MapPass38Round5(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn('if type(roster) ~= "table" or type(roster.all) ~= "table" then\n\t\treturn 0, {}\n\tend', s, str(p))
            self.assertLess(s.index('if type(roster) ~= "table" or type(roster.all) ~= "table" then\n\t\treturn 0, {}\n\tend'), s.rindex('local bad, total = {}, 0'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
