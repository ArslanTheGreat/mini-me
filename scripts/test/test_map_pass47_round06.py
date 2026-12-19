"""Map audit pass 47 round 06: Great Tree deck 4141 left and right openings had unguarded edge beside the bridge and flight lanes (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass47Round06(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'GreatTreeRoute.luau').read_text(encoding='utf-8')
            for text in (
                '["4141:22.8:786"] = { left = 2.6, right = 3.2 }',
                'local lane = if type(open) == "number"',
            ):
                self.assertIn(text, s, 'GreatTreeRoute.luau/' + base.name)
            for text in (
            ):
                self.assertNotIn(text, s, 'GreatTreeRoute.luau/' + base.name)
        self.assertEqual((BETA / 'GreatTreeRoute.luau').read_text(encoding='utf-8'), (MAP / 'GreatTreeRoute.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
