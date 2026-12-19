"""Map audit pass 48 round 11: Cutting prompt used a raw hold value without a finite non-negative guard (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass48Round11(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'CuttingHouse.luau').read_text(encoding='utf-8')
            for text in (
                'local cutHold = safeNumber(Economy.cutHoldSeconds, 0.35)',
                'if cutHold < 0 then',
                'prompt.HoldDuration = cutHold',
            ):
                self.assertIn(text, s, 'CuttingHouse.luau/' + base.name)
            for text in (
                'prompt.HoldDuration = Economy.cutHoldSeconds or 0.35',
            ):
                self.assertNotIn(text, s, 'CuttingHouse.luau/' + base.name)
        self.assertEqual((BETA / 'CuttingHouse.luau').read_text(encoding='utf-8'), (MAP / 'CuttingHouse.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
