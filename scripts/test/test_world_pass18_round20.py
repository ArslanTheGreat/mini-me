"""World pass 18 round 20: CuttingHouse.build guards a bad solidGroundY."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / 'projects/hidden-gems-beta/src/server/CuttingHouse.luau'
M = ROOT / 'projects/hidden-gems/Server/CuttingHouse.luau'


class T(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            body = s[s.index("function CuttingHouse.build(solidGroundY)"):s.index("local wood = Color3.fromRGB(126, 94, 64)")]
            self.assertIn('local y = safeNumber(solidGroundY, 4)', body, str(p))
            self.assertIn('local base = CFrame.new(4148, y, 764)', body, str(p))
            self.assertLess(body.index('safeNumber(solidGroundY, 4)'), body.index('CFrame.new(4148, y, 764)'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
