"""Map audit pass 45 round 04: bough deck back rail blocks the hollow and bridge doorway (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/GreatTreeRoute.luau"
M = ROOT / "projects/hidden-gems/Server/GreatTreeRoute.luau"


class MapPass45Round04(unittest.TestCase):
    def test_fix(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn("local open = gap and ((idx == 1 and gap.back) or (idx == 2 and gap.front) or (idx == 3 and gap.left) or (idx == 4 and gap.right))", s, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
