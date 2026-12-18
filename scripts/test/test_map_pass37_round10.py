"""Map audit pass 37 round 10: Chibi.build rejects non-table girl."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/shared/Chibi.luau"
M = ROOT / "projects/hidden-gems/Shared/Chibi.luau"


class MapPass37Round10(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn('if type(girl) ~= "table" then\n\t\treturn nil\n\tend', s, str(p))
            self.assertLess(s.index('if type(girl) ~= "table" then\n\t\treturn nil\n\tend'), s.index('model.Name = "Chibi_" .. girl.id'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
