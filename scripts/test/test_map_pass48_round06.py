"""Map audit pass 48 round 06: Claim.collect cleared pending before DeepWell.addDust and lost Shards on failure (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass48Round06(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'Claim.luau').read_text(encoding='utf-8')
            for text in (
                'Pass 48: pending was cleared before the payout',
                'if not ok then\n\t\tsetPendingText(plot)',
                'plot.pending = math.max(0, plot.pending - amount)',
            ):
                self.assertIn(text, s, 'Claim.luau/' + base.name)
            for text in (
                'plot.pending = 0',
            ):
                self.assertNotIn(text, s, 'Claim.luau/' + base.name)
        self.assertEqual((BETA / 'Claim.luau').read_text(encoding='utf-8'), (MAP / 'Claim.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
