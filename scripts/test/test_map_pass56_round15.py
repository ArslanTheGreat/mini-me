"""Map audit pass 56 round 15: ZoneLight reads a non-finite root position (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FILES = [ROOT / "projects/hidden-gems-beta/src/server/ZoneLight.luau", ROOT / "projects/hidden-gems/Server/ZoneLight.luau"]

class MapPass56Round15(unittest.TestCase):
    def test_fix(self):
        for p in FILES:
            s = p.read_text(encoding="utf-8")
            self.assertIn('local position = root and root:IsA("BasePart") and root.Position or nil', s, str(p))
            self.assertIn('if position and typeof(position) == "Vector3" and position.X == position.X and position.Y == position.Y and position.Z == position.Z and math.abs(position.X) ~= math.huge and math.abs(position.Y) ~= math.huge and math.abs(position.Z) ~= math.huge then', s, str(p))
            self.assertIn('area = root and root:IsA("BasePart") and zoneOf(root.Position) or nil', s, str(p))
        self.assertEqual(FILES[0].read_text(encoding="utf-8"), FILES[1].read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
