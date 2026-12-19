"""Map audit pass 47 round 12: Great Tree Z stairs had no clear high side guards under the 3.6 rails (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass47Round12(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'GreatTreeRoute.luau').read_text(encoding='utf-8')
            for text in (
                'CFrame.new(x + side * (width / 2 + 0.15), y + 4, z), Vector3.new(0.3, 8, math.abs(run) + 0.4)',
            ):
                self.assertIn(text, s, 'GreatTreeRoute.luau/' + base.name)
            for text in (
            ):
                self.assertNotIn(text, s, 'GreatTreeRoute.luau/' + base.name)
        self.assertEqual((BETA / 'GreatTreeRoute.luau').read_text(encoding='utf-8'), (MAP / 'GreatTreeRoute.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
