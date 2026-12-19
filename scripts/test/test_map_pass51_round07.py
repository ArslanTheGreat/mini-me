"""Map audit pass 51 round 07: Hidden old crown, shrub, flower, ivy and cloud balls in RusticShapes kept CanCollide=true, leaving invisible colliders. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass51Round07(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'RusticShapes.luau').read_text(encoding='utf-8')
            for text in (
                'd.CanCollide = false',
            ):
                self.assertIn(text, s, 'RusticShapes.luau' + "/" + base.name)
            for text in (

            ):
                self.assertNotIn(text, s, 'RusticShapes.luau' + "/" + base.name)
        self.assertEqual((BETA / 'RusticShapes.luau').read_text(encoding='utf-8'), (MAP / 'RusticShapes.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
