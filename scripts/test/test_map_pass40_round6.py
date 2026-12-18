"""Map audit pass 40 round 6: CuttingHouse.start has a started guard."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/CuttingHouse.luau"
M = ROOT / "projects/hidden-gems/Server/CuttingHouse.luau"


class MapPass40Round6(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index('function CuttingHouse.start()'):s.index('local ray = RaycastParams.new()', s.index('function CuttingHouse.start()'))]
            self.assertIn('if started then\n\t\treturn\n\tend\n\tstarted = true', block, str(p))
            self.assertLess(block.index('if started then\n\t\treturn\n\tend\n\tstarted = true'), block.index('local y = 4'), str(p))
            self.assertLess(s.index("local started = false"), s.index("function CuttingHouse.start()"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
