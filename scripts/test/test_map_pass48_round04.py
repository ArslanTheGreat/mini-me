"""Map audit pass 48 round 04: Claim restorePlots left the Claim plot prompt and UNCLAIMED sign on a restored owned plot (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass48Round04(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'Claim.luau').read_text(encoding='utf-8')
            for text in (
                'Pass 48: a restored owned plot kept the Claim plot prompt',
                'setLine(plot.sign, 1, saved.name .. " - PLOT " .. plot.index',
            ):
                self.assertIn(text, s, 'Claim.luau/' + base.name)
            for text in (
            ):
                self.assertNotIn(text, s, 'Claim.luau/' + base.name)
        self.assertEqual((BETA / 'Claim.luau').read_text(encoding='utf-8'), (MAP / 'Claim.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
