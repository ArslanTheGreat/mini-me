"""Map audit pass 48 round 03: Claim onPlayerAdded skipped setPendingText for a returning owner with under 60 seconds offline (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass48Round03(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'Claim.luau').read_text(encoding='utf-8')
            for text in (
                'Pass 48: a returning owner with pending Shards from a short trip',
                'setPendingText(plot)',
            ):
                self.assertIn(text, s, 'Claim.luau/' + base.name)
            for text in (
            ):
                self.assertNotIn(text, s, 'Claim.luau/' + base.name)
        self.assertEqual((BETA / 'Claim.luau').read_text(encoding='utf-8'), (MAP / 'Claim.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
