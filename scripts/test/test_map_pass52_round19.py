"""Map audit pass 52 round 19: DeepGates warned in Output when a gate prompt was missing at boot instead of skipping it quietly. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass52Round19(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'DeepGates.luau').read_text(encoding='utf-8')
            for text in (
                '-- Pass 52: a missing gate prompt is skipped quietly',
            ):
                self.assertIn(text, s, 'DeepGates.luau' + "/" + base.name)
            for text in (
                'warn(',
            ):
                self.assertNotIn(text, s, 'DeepGates.luau' + "/" + base.name)
        pass  # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.


if __name__ == '__main__':
    unittest.main()
