"""Map audit pass 38 round 14: wordFor rejects non-number or NaN share."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/shared/GemkinPools.luau"
M = ROOT / "projects/hidden-gems/Shared/GemkinPools.luau"


class MapPass38Round14(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn('if type(share) ~= "number" or share ~= share or math.abs(share) == math.huge then\n\t\treturn "exceptional"\n\tend', s, str(p))
            self.assertLess(s.index('if type(share) ~= "number" or share ~= share or math.abs(share) == math.huge then\n\t\treturn "exceptional"\n\tend'), s.rindex('if share >= 0.30 then'), str(p))
        b = B.read_text(encoding="utf-8")
        m = M.read_text(encoding="utf-8")
        self.assertEqual(b[b.index("local Pools = {}"):], m[m.index("local Pools = {}"):],
                         "BETA/map copies differ after the optional GemkinMining preamble")


if __name__ == "__main__":
    unittest.main()
