"""Map audit pass 47 round 03: RusticLook deck guards were 3.6 tall and the X rails only 1.5 above the deck, so both could be jumped (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass47Round03(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'RusticLook.luau').read_text(encoding='utf-8')
            for text in (
                'Vector3.new(0.3, 10, size.Z - 0.3)',
                'CFrame.new(cf.X, deckTop + 5, edgeZ), Vector3.new(size.X - 0.3, 10, 0.3)',
                'deckTop + 5, edgeZ), Vector3.new(usable - 0.1, 10, 0.3)',
            ):
                self.assertIn(text, s, 'RusticLook.luau/' + base.name)
            for text in (
                'deckTop + 1.5',
                'Vector3.new(size.X - 0.3, 3.6, 0.3)',
            ):
                self.assertNotIn(text, s, 'RusticLook.luau/' + base.name)
        self.assertEqual((BETA / 'RusticLook.luau').read_text(encoding='utf-8'), (MAP / 'RusticLook.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
