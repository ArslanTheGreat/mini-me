"""Map audit pass 48 round 02: Claim PlayerRemoving left the collect prompt enabled after the owner left (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass48Round02(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'Claim.luau').read_text(encoding='utf-8')
            for text in (
                'Pass 48: the collect prompt stayed on screen for other players after the owner left.',
                'if plot.collectPrompt then\n\t\t\t\tplot.collectPrompt.Enabled = false\n\t\t\tend',
            ):
                self.assertIn(text, s, 'Claim.luau/' + base.name)
            for text in (
            ):
                self.assertNotIn(text, s, 'Claim.luau/' + base.name)
        self.assertEqual((BETA / 'Claim.luau').read_text(encoding='utf-8'), (MAP / 'Claim.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
