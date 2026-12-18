"""Map audit pass 39 round 8: RigPart.joint rejects empty key."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/shared/RigPart.luau"
M = ROOT / "projects/hidden-gems/Shared/RigPart.luau"


class MapPass39Round8(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index('function RigPart.joint(model, key)'):s.index('if found and found:IsA("Motor6D") then', s.index('function RigPart.joint(model, key)'))]
            self.assertIn('if key == "" then\n\t\treturn nil\n\tend', block, str(p))
            self.assertLess(block.index('if key == "" then\n\t\treturn nil\n\tend'), block.index('local names = RigPart.JOINTS[key] or { key }'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
