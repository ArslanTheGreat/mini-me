"""Map audit pass 47 round 19: TravelDoors groundAt and arrival fell back from a missed ray instead of measuring a CanQuery=false floor (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass47Round19(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'TravelDoors.luau').read_text(encoding='utf-8')
            for text in (
                'local function floorAt(',
                'workspace:GetPartBoundsInBox(CFrame.new(x, safeFallback + 3, z), Vector3.new(2.5, 16, 2.5), floorOverlap)',
                'local ground = floorAt(p.X, p.Z, p.Y, char)',
                'return floorAt(x, z, safeFallback, ignore) or safeFallback',
            ):
                self.assertIn(text, s, 'TravelDoors.luau/' + base.name)
            for text in (
                'local ground = groundAt(p.X, p.Z, p.Y, char)',
            ):
                self.assertNotIn(text, s, 'TravelDoors.luau/' + base.name)
        self.assertEqual((BETA / 'TravelDoors.luau').read_text(encoding='utf-8'), (MAP / 'TravelDoors.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
