"""Map audit pass 48 round 05: Claim enabled Collect and paid 0 for pending between 0.5 and 0.99 Shards (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass48Round05(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'Claim.luau').read_text(encoding='utf-8')
            for text in (
                'math.floor(plot.pending) >= 1',
                'plot.pending < 1 then',
                'if amount < 1 then',
            ):
                self.assertIn(text, s, 'Claim.luau/' + base.name)
            for text in (
                'plot.pending > 0.5',
                'plot.pending < 0.5 then',
            ):
                self.assertNotIn(text, s, 'Claim.luau/' + base.name)
        self.assertEqual((BETA / 'Claim.luau').read_text(encoding='utf-8'), (MAP / 'Claim.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
