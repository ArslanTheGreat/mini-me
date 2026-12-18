"""Map audit pass 38 round 20: VaultDress.gather rejects non-Instance input."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/VaultDress.luau"
M = ROOT / "projects/hidden-gems/Server/VaultDress.luau"


class MapPass38Round20(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn('if typeof(inst) ~= "Instance" then\n\t\t\treturn\n\t\tend', s, str(p))
            self.assertLess(s.index('if typeof(inst) ~= "Instance" then\n\t\t\treturn\n\t\tend'), s.rindex('for _, d in ipairs(inst:GetDescendants()) do'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
