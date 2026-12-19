"""Map audit pass 46 round 20: Clutter carved sign blocked the plaza-to-climb junction and faced away (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass46Round20(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'Clutter.luau').read_text(encoding='utf-8')
            for text in ('{ Vector3.new(4090, 12, 800), Vector3.new(4104, 12, 786), 3.2 }', 'plaza to climb junction', '{ carvedSign, Vector3.new(4090, 12, 794), 112, 2 }'):
                self.assertIn(text, s, 'Clutter.luau/' + base.name)
            for text in ():
                self.assertNotIn(text, s, 'Clutter.luau/' + base.name)
        self.assertEqual((BETA / 'Clutter.luau').read_text(encoding='utf-8'), (MAP / 'Clutter.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
