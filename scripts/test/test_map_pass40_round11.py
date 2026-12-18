"""Map audit pass 40 round 11: Chibi.build rejects a girl row without a string id."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/shared/Chibi.luau"
M = ROOT / "projects/hidden-gems/Shared/Chibi.luau"


class MapPass40Round11(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index('function Chibi.build(parent, girl, cf, scale, anchored)'):s.index('local root = part(model', s.index('function Chibi.build(parent, girl, cf, scale, anchored)'))]
            self.assertIn('if type(girl.id) ~= "string" or girl.id == "" then\n\t\treturn nil\n\tend', block, str(p))
            self.assertLess(block.index('if type(girl.id) ~= "string" or girl.id == "" then\n\t\treturn nil\n\tend'), block.index('model.Name = "Chibi_" .. girl.id'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
