"""Map audit pass 51 round 20: GreatTreeRoute set CanQuery=false on every solid deck, step and landing, so camera and interaction rays ignored the walk surfaces. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass51Round20(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'GreatTreeRoute.luau').read_text(encoding='utf-8')
            for text in (
                'p.CanQuery = collide and true or false',
            ):
                self.assertIn(text, s, 'GreatTreeRoute.luau' + "/" + base.name)
            for text in (
                '\tp.CanQuery = false',
            ):
                self.assertNotIn(text, s, 'GreatTreeRoute.luau' + "/" + base.name)
        self.assertEqual((BETA / 'GreatTreeRoute.luau').read_text(encoding='utf-8'), (MAP / 'GreatTreeRoute.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
