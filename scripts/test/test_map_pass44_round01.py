"""Map audit pass 44 round 01: hoist rope spans hook top to arm underside (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/Claim.luau"
M = ROOT / "projects/hidden-gems/Server/Claim.luau"


class MapPass44Round01(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertNotIn("Vector3.new(0.12, 0.66, 0.12), hoistAt + Vector3.new(6.2, 7.57, 0)", s, str(p))
            self.assertIn('local rope = part(model, "Hoist rope", Vector3.new(0.12, 0.78, 0.12), hoistAt + Vector3.new(6.2, 7.64, 0),', s, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
