"""Map audit pass 36 round 19: RigPart.part rejects bad input before use."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/shared/RigPart.luau"
M = ROOT / "projects/hidden-gems/Shared/RigPart.luau"


class MapPass36Round19(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            a = s.index('function RigPart.part(model, name)')
            block = s[a:s.index('if found and found:IsA("BasePart") then', a) + len('if found and found:IsA("BasePart") then')]
            guard = 'if typeof(model) ~= "Instance" or type(name) ~= "string" then\n\t\treturn nil\n\tend'
            self.assertIn(guard, block, str(p))
            self.assertLess(block.index(guard), block.index('local found = model:FindFirstChild(name)'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
