"""Map audit pass 51 round 17: The 0.16 thin queue rail at the Cutting House line was collidable and snagged players. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass51Round17(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'Clutter.luau').read_text(encoding='utf-8')
            for text in (
                'Vector3.new(0.16, 0.16, 6.8), C.timberDark, M.Wood, false',
            ):
                self.assertIn(text, s, 'Clutter.luau' + "/" + base.name)
            for text in (
                'Vector3.new(0.16, 0.16, 6.8), C.timberDark, M.Wood, true',
            ):
                self.assertNotIn(text, s, 'Clutter.luau' + "/" + base.name)
        self.assertEqual((BETA / 'Clutter.luau').read_text(encoding='utf-8'), (MAP / 'Clutter.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
