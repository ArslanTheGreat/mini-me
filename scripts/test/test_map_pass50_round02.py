"""Map audit pass 50 round 02: The cutting board TextLabel filled the whole face and could clip letters at the board edge. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass50Round02(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'CuttingHouse.luau').read_text(encoding='utf-8')
            for text in (
                'text.Size = UDim2.fromScale(0.92, 0.78)',
                'text.Position = UDim2.fromScale(0.04, 0.11)',
                'text.TextWrapped = false',
            ):
                self.assertIn(text, s, 'CuttingHouse.luau' + "/" + base.name)
            for text in (
                'text.Size = UDim2.fromScale(1, 1)',
            ):
                self.assertNotIn(text, s, 'CuttingHouse.luau' + "/" + base.name)
        self.assertEqual((BETA / 'CuttingHouse.luau').read_text(encoding='utf-8'), (MAP / 'CuttingHouse.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
