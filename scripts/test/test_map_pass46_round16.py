"""Map audit pass 46 round 16: ServerGuard moveToVillage used spawn centre plus 4 not the measured floor (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass46Round16(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'ServerGuard.luau').read_text(encoding='utf-8')
            for text in ('plate.Position.Y + plate.Size.Y / 2', 'Vector3.new(sx, top + 3.0, sz)'):
                self.assertIn(text, s, 'ServerGuard.luau/' + base.name)
            for text in ('spot.Position + Vector3.new(0, 4, 0)',):
                self.assertNotIn(text, s, 'ServerGuard.luau/' + base.name)


if __name__ == '__main__':
    unittest.main()
