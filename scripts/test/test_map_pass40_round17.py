"""Map audit pass 40 round 17: RigPart.joint normalises a non-table JOINT entry."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/shared/RigPart.luau"
M = ROOT / "projects/hidden-gems/Shared/RigPart.luau"


class MapPass40Round17(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index('function RigPart.joint(model, key)'):s.index('if found and found:IsA("Motor6D") then', s.index('function RigPart.joint(model, key)'))]
            self.assertIn('if type(names) ~= "table" then\n\t\tnames = { key }\n\tend', block, str(p))
            self.assertLess(block.index('if type(names) ~= "table" then\n\t\tnames = { key }\n\tend'), block.index('for _, name in ipairs(names) do'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
