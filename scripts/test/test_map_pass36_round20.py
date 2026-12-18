"""Map audit pass 36 round 20: RigPart.joint rejects bad input before use."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/shared/RigPart.luau"
M = ROOT / "projects/hidden-gems/Shared/RigPart.luau"


class MapPass36Round20(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            a = s.index('function RigPart.joint(model, key)')
            block = s[a:s.index('if found and found:IsA("Motor6D") then', a) + len('if found and found:IsA("Motor6D") then')]
            guard = 'if typeof(model) ~= "Instance" or type(key) ~= "string" then\n\t\treturn nil\n\tend'
            self.assertIn(guard, block, str(p))
            self.assertLess(block.index(guard), block.index('local names = RigPart.JOINTS[key] or { key }'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
