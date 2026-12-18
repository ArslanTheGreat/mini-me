"""Map audit pass 39 round 3: guidebook rules freeFloors guard."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/shared/GemkinGuidebook.luau"
M = ROOT / "projects/hidden-gems/Shared/GemkinGuidebook.luau"


class MapPass39Round3(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn('if type(rules) ~= "table" then\n\trules = { freeFloors = { 0, 1 }, price = { [0] = 0, [1] = 0, [2] = 75 } }\nend\nif type(rules.freeFloors) ~= "table" then\n\trules.freeFloors = { 0, 1 }\nend', s, str(p))
            self.assertLess(s.index('if type(rules) ~= "table" then\n\trules = { freeFloors = { 0, 1 }, price = { [0] = 0, [1] = 0, [2] = 75 } }\nend\nif type(rules.freeFloors) ~= "table" then\n\trules.freeFloors = { 0, 1 }\nend'), s.index('for _, floor in ipairs(rules.freeFloors) do'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
