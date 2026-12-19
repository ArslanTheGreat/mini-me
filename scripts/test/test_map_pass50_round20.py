"""Map audit pass 50 round 20: The climb mark billboard stayed light-influenced and went dark at night. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass50Round20(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'GreatTreeRoute.luau').read_text(encoding='utf-8')
            for text in (
                'board.LightInfluence = 0',
            ):
                self.assertIn(text, s, 'GreatTreeRoute.luau' + "/" + base.name)
            for text in (
            ):
                self.assertNotIn(text, s, 'GreatTreeRoute.luau' + "/" + base.name)
        self.assertEqual((BETA / 'GreatTreeRoute.luau').read_text(encoding='utf-8'), (MAP / 'GreatTreeRoute.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
