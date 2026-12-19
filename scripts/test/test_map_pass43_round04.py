"""Map audit pass 43 round 04: roof posts stop under roof (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/RusticFinish.luau"
M = ROOT / "projects/hidden-gems/Server/RusticFinish.luau"


class MapPass43Round04(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertNotIn('part("Roof post", CFrame.new(d.Position.X + c[1] * (w / 2 - 0.4), d.Position.Y + 3.2, d.Position.Z + c[2] * (dp / 2 - 0.4)),\n\t\t\t\t\tVector3.new(0.28, 6.2, 0.28), P.timber, M.Wood, true)', s, str(p))
            self.assertIn('local ridgeY = d.Position.Y + 5.9\n\t\t\tfor _, c in ipairs({ { -1, -1 }, { -1, 1 }, { 1, -1 }, { 1, 1 } }) do\n\t\t\t\tlocal px = d.Position.X + c[1] * (w / 2 - 0.4)\n\t\t\t\tlocal roofX = d.Position.X + c[1] * w * 0.26\n\t\t\t\tlocal roofAngle = math.rad(-16 * c[1])\n\t\t\t\tlocal roofY = ridgeY + (px - roofX) * math.sin(roofAngle) - 0.13 * math.cos(math.rad(16))\n\t\t\t\tlocal postBottom = d.Position.Y + 0.1\n\t\t\t\tlocal postHeight = math.max(0.4, roofY - postBottom)\n\t\t\t\tpart("Roof post", CFrame.new(px, postBottom + postHeight / 2, d.Position.Z + c[2] * (dp / 2 - 0.4)),\n\t\t\t\t\tVector3.new(0.28, postHeight, 0.28), P.timber, M.Wood, true)', s, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
