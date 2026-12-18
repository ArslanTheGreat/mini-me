"""Map audit pass 39 round 4: guidebook rules price guard."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/shared/GemkinGuidebook.luau"
M = ROOT / "projects/hidden-gems/Shared/GemkinGuidebook.luau"


class MapPass39Round4(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn('if type(rules.price) ~= "table" then\n\trules.price = {}\nend', s, str(p))
            self.assertLess(s.index('if type(rules.price) ~= "table" then\n\trules.price = {}\nend'), s.index('local function pageFor(floor)'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
