"""AreaLight.start skips non-finite seam core positions.

Fresh fault: Light.start summed seam core Positions without a finite check, so one malformed core poisoned the bottom tier anchor and raycast.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / 'projects/hidden-gems-beta/src/server/AreaLight.luau'
M = ROOT / 'projects/hidden-gems/Server/AreaLight.luau'


class T(unittest.TestCase):
    def test_seam_cores_require_finite_position(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index('local seamSum, seamN = Vector3.new(0, 0, 0), 0'):s.index('local bottom =')]
            self.assertIn('\t\t\tlocal sp = d.Position\n\t\t\tif sp.X == sp.X and sp.Y == sp.Y and sp.Z == sp.Z and math.abs(sp.X) ~= math.huge and math.abs(sp.Y) ~= math.huge and math.abs(sp.Z) ~= math.huge then\n\t\t\t\tseamSum += sp\n\t\t\t\tseamN += 1\n\t\t\tend', block, str(p))
            self.assertLess(block.index('local sp = d.Position'), block.index('seamSum += sp'), str(p))
            self.assertLess(block.index('seamSum += sp'), block.index('seamN += 1'), str(p))
            self.assertNotIn('seamSum += d.Position', block, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
