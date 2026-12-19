"""Map audit pass 46 round 06: RouteScan filled early cells before the fill share limit was known (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass46Round06(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'RouteScan.luau').read_text(encoding='utf-8')
            for text in ('local gapsAt = {}', 'if fill and cells > 0 and (gaps / cells) <= FILL_SHARE_LIMIT then'):
                self.assertIn(text, s, 'RouteScan.luau/' + base.name)
            for text in ('local share = gaps / cells\n\t\t\t\t\t\tif share <= FILL_SHARE_LIMIT then',):
                self.assertNotIn(text, s, 'RouteScan.luau/' + base.name)
        self.assertEqual((BETA / 'RouteScan.luau').read_text(encoding='utf-8'), (MAP / 'RouteScan.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
