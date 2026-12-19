"""Map audit pass 47 round 02: Great Tree hollow trunk lintel left 6.0 studs over the hollow floor (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass47Round02(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'GreatTreeRoute.luau').read_text(encoding='utf-8')
            for text in (
                'part("Hollow trunk", CFrame.new(4160, 40.8, 776), Vector3.new(2.6, 2.4, 1.2), P.trunk, M.Wood, false)',
            ):
                self.assertIn(text, s, 'GreatTreeRoute.luau/' + base.name)
            for text in (
                'part("Hollow trunk", CFrame.new(4160, 40.8, 776), Vector3.new(2.6, 2.4, 1.2), P.trunk, M.Wood, true)',
            ):
                self.assertNotIn(text, s, 'GreatTreeRoute.luau/' + base.name)
        self.assertEqual((BETA / 'GreatTreeRoute.luau').read_text(encoding='utf-8'), (MAP / 'GreatTreeRoute.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
