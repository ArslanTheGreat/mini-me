"""World pass 21 round 18: TravelDoors._corral rejects non-finite size or at."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / 'projects/hidden-gems-beta/src/server/TravelDoors.luau'
M = ROOT / 'projects/hidden-gems/Server/TravelDoors.luau'


class T(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            body = s[s.index("local function _corral(parent: Instance, name: string, size: Vector3, at: Vector3, colour: Color3, material: Enum.Material)"):s.index("local function groundAt(x: number, z: number, fallback: number, ignore: Instance?): number")]
            self.assertIn('or size.X ~= size.X or size.Y ~= size.Y or size.Z ~= size.Z', body, str(p))
            self.assertIn('or at.X ~= at.X or at.Y ~= at.Y or at.Z ~= at.Z', body, str(p))
            self.assertIn('return nil', body, str(p))
            self.assertLess(body.index('size.X ~= size.X'), body.index('Instance.new("Part")'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
