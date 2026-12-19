"""Map audit pass 51 round 06: Hidden old geology spheres in RusticForms kept CanCollide, CanQuery and CanTouch on inside the new rock slabs. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass51Round06(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'RusticForms.luau').read_text(encoding='utf-8')
            for text in (
                'd.CanCollide = false',
                'd.CanQuery = false',
                'd.CanTouch = false',
            ):
                self.assertIn(text, s, 'RusticForms.luau' + "/" + base.name)
            for text in (

            ):
                self.assertNotIn(text, s, 'RusticForms.luau' + "/" + base.name)
        self.assertEqual((BETA / 'RusticForms.luau').read_text(encoding='utf-8'), (MAP / 'RusticForms.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
