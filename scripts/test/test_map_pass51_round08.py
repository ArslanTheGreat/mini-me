"""Map audit pass 51 round 08: Hidden old shapes in RusticShapes kept CanTouch and CanQuery on, leaving invisible touch handlers and query hits. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass51Round08(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'RusticShapes.luau').read_text(encoding='utf-8')
            for text in (
                'd.CanTouch = false',
                'd.CanQuery = false',
            ):
                self.assertIn(text, s, 'RusticShapes.luau' + "/" + base.name)
            for text in (

            ):
                self.assertNotIn(text, s, 'RusticShapes.luau' + "/" + base.name)
        self.assertEqual((BETA / 'RusticShapes.luau').read_text(encoding='utf-8'), (MAP / 'RusticShapes.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
