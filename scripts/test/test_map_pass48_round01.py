"""Map audit pass 48 round 01: Claim setPendingText enabled the collect prompt even when no owner was online (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass48Round01(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'Claim.luau').read_text(encoding='utf-8')
            for text in (
                'plot.collectPrompt.Enabled = player ~= nil',
                'plot.collectPrompt.ActionText = "Collect " .. math.floor(plot.pending)',
            ):
                self.assertIn(text, s, 'Claim.luau/' + base.name)
            for text in (
                'plot.collectPrompt.Enabled = true',
            ):
                self.assertNotIn(text, s, 'Claim.luau/' + base.name)
        self.assertEqual((BETA / 'Claim.luau').read_text(encoding='utf-8'), (MAP / 'Claim.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
