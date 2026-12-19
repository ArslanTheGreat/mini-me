"""Map audit pass 46 round 07: RouteScan 4.8 slab overhung the 4-stud hole cell into open edges (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass46Round07(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'RouteScan.luau').read_text(encoding='utf-8')
            for text in ('p.Size = Vector3.new(GRID, 1, GRID)', 'p.CanTouch = false'):
                self.assertIn(text, s, 'RouteScan.luau/' + base.name)
            for text in ('GRID + 0.8',):
                self.assertNotIn(text, s, 'RouteScan.luau/' + base.name)
        self.assertEqual((BETA / 'RouteScan.luau').read_text(encoding='utf-8'), (MAP / 'RouteScan.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
