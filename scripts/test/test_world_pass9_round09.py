"""World pass 9 round 9: SeamRush freeSpot validates FIRST_SPOT as a finite Vector3."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "SeamRush.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "SeamRush.luau"


class T(unittest.TestCase):
    def test_first_spot_requires_finite_vector3(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            body = s[s.index("local function freeSpot("):s.index("-- ---------------------------------------------------------------- the announcement")]
            self.assertIn("local function finite(value)", body, str(p))
            self.assertLess(body.index("local function finite(value)"), body.index("if SeamRush.FIRST_SPOT then"), str(p))
            self.assertIn('if typeof(spot) == "Vector3" and finite(spot.X) and finite(spot.Y) and finite(spot.Z) then', body, str(p))
            self.assertLess(body.index('if typeof(spot) == "Vector3"'), body.index("return spot"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
