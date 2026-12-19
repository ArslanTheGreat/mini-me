"""Map audit pass 50 round 19: The climb mark label filled the whole billboard and could clip the last word at the edge. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass50Round19(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'GreatTreeRoute.luau').read_text(encoding='utf-8')
            for text in (
                'label.Size = UDim2.fromScale(0.92, 0.8)',
                'label.Position = UDim2.fromScale(0.04, 0.1)',
            ):
                self.assertIn(text, s, 'GreatTreeRoute.luau' + "/" + base.name)
            for text in (
                'label.Size = UDim2.fromScale(1, 1)',
            ):
                self.assertNotIn(text, s, 'GreatTreeRoute.luau' + "/" + base.name)
        self.assertEqual((BETA / 'GreatTreeRoute.luau').read_text(encoding='utf-8'), (MAP / 'GreatTreeRoute.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
