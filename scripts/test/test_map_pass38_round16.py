"""Map audit pass 38 round 16: BibleSweep.addRim rejects non-Instance input."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/BibleSweep.luau"
M = ROOT / "projects/hidden-gems/Server/BibleSweep.luau"


class MapPass38Round16(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn('if typeof(instance) ~= "Instance" then\n\t\treturn false\n\tend', s, str(p))
            self.assertLess(s.index('if typeof(instance) ~= "Instance" then\n\t\treturn false\n\tend'), s.rindex('if instance:FindFirstChild("Rim")'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
