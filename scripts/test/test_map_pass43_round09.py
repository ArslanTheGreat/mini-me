"""Map audit pass 43 round 09: Hoist rope under hook (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/Claim.luau"
M = ROOT / "projects/hidden-gems/Server/Claim.luau"


class MapPass43Round09(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertNotIn('local hook = part(model, "Hoist hook", Vector3.new(0.7, 0.7, 0.7), hoistAt + Vector3.new(6.2, 7.5, 0),\n\t\tColor3.fromRGB(212, 186, 120), Enum.Material.Metal)\n\tlocal rope = part(model, "Hoist rope", Vector3.new(0.12, 2.6, 0.12), armBase * CFrame.new(3.6, -0.6, 0),\n\t\tColor3.fromRGB(60, 52, 44), Enum.Material.SmoothPlastic)', s, str(p))
            self.assertIn('local hook = part(model, "Hoist hook", Vector3.new(0.7, 0.7, 0.7), hoistAt + Vector3.new(6.2, 6.9, 0),\n\t\tColor3.fromRGB(212, 186, 120), Enum.Material.Metal)\n\tlocal rope = part(model, "Hoist rope", Vector3.new(0.12, 0.78, 0.12), hoistAt + Vector3.new(6.2, 7.64, 0),\n\t\tColor3.fromRGB(60, 52, 44), Enum.Material.SmoothPlastic)', s, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
