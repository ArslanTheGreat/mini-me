"""Map audit pass 47 round 09: Great Tree closed deck edges had only a 3.6 jumpable handrail and no clear guard wall (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass47Round09(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'GreatTreeRoute.luau').read_text(encoding='utf-8')
            for text in (
                'part("Route edge guard", CFrame.new(ex, cy + 5, ez), Vector3.new(sx, 10, sz)',
                'edgeGuard(e[1], e[2], e[3], 0.3)',
                'edgeGuard(e[1], e[2], 0.3, e[3])',
            ):
                self.assertIn(text, s, 'GreatTreeRoute.luau/' + base.name)
            for text in (
            ):
                self.assertNotIn(text, s, 'GreatTreeRoute.luau/' + base.name)
        self.assertEqual((BETA / 'GreatTreeRoute.luau').read_text(encoding='utf-8'), (MAP / 'GreatTreeRoute.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
