"""Map audit pass 52 round 17: UltimateBoot warned in Output when GirlUltimate could not load on boot instead of skipping quietly. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass52Round17(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'UltimateBoot.luau').read_text(encoding='utf-8')
            for text in (
                '-- Pass 52: a missing ultimate is skipped quietly',
            ):
                self.assertIn(text, s, 'UltimateBoot.luau' + "/" + base.name)
            for text in (
                'warn(',
            ):
                self.assertNotIn(text, s, 'UltimateBoot.luau' + "/" + base.name)
        self.assertEqual((BETA / 'UltimateBoot.luau').read_text(encoding='utf-8'), (MAP / 'UltimateBoot.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
