"""Map audit pass 38 round 6: Chibi.animate rejects non-Instance model."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/shared/Chibi.luau"
M = ROOT / "projects/hidden-gems/Shared/Chibi.luau"


class MapPass38Round6(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn('if typeof(model) ~= "Instance" then\n\t\treturn nil\n\tend', s, str(p))
            self.assertLess(s.index('if typeof(model) ~= "Instance" then\n\t\treturn nil\n\tend'), s.rindex('local root = model.PrimaryPart'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
