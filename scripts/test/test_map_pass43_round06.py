"""Map audit pass 43 round 06: Fence brace (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/RusticForms.luau"
M = ROOT / "projects/hidden-gems/Server/RusticForms.luau"


class MapPass43Round06(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertNotIn('part("Fence brace", d.CFrame * CFrame.Angles(0, 0, math.rad(28)), Vector3.new(d.Size.X * 0.9, 0.28, 0.28),\n\t\t\t\t\tP.timberMid, M.WoodPlanks, detail)', s, str(p))
            self.assertIn('local alongZ = d.Size.Z > d.Size.X\n\t\t\t\tlocal braceLength = (if alongZ then d.Size.Z else d.Size.X) * 0.9\n\t\t\t\tlocal braceCf = if alongZ then d.CFrame * CFrame.Angles(0, math.pi / 2, 0) * CFrame.Angles(0, 0, math.rad(28)) else d.CFrame * CFrame.Angles(0, 0, math.rad(28))\n\t\t\t\tpart("Fence brace", braceCf, Vector3.new(braceLength, 0.28, 0.28), P.timberMid, M.WoodPlanks, detail)', s, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
