"""Map audit pass 50 round 11: setLine kept a stale colour when called with nil, so a cleared line could colour later text wrong. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass50Round11(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'Claim.luau').read_text(encoding='utf-8')
            for text in (
                'd.TextColor3 = colour or Color3.fromRGB(240, 236, 226)',
            ):
                self.assertIn(text, s, 'Claim.luau' + "/" + base.name)
            for text in (
                'if colour then',
            ):
                self.assertNotIn(text, s, 'Claim.luau' + "/" + base.name)
        self.assertEqual((BETA / 'Claim.luau').read_text(encoding='utf-8'), (MAP / 'Claim.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
