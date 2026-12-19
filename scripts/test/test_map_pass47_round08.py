"""Map audit pass 47 round 08: Great Tree lookout front opening left sides of the stair lane open (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass47Round08(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'GreatTreeRoute.luau').read_text(encoding='utf-8')
            for text in (
                '["4160:40.2:762"] = { front = 3.2 }',
                'local lane = if type(open) == "number"',
            ):
                self.assertIn(text, s, 'GreatTreeRoute.luau/' + base.name)
            for text in (
            ):
                self.assertNotIn(text, s, 'GreatTreeRoute.luau/' + base.name)
        self.assertEqual((BETA / 'GreatTreeRoute.luau').read_text(encoding='utf-8'), (MAP / 'GreatTreeRoute.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
