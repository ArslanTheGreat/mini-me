"""Map audit pass 50 round 15: The door sign plate sat at z -0.62 and sank 0.105 into the lintel face. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass50Round15(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'TravelDoors.luau').read_text(encoding='utf-8')
            for text in (
                'local signSize = Vector3.new(w - 2.2, 1.1, 0.25)',
                'local signZ = -(post / 2 + signSize.Z / 2)',
            ):
                self.assertIn(text, s, 'TravelDoors.luau' + "/" + base.name)
            for text in (
                'at(0, h - Cfg.lintel / 2, -0.62)',
            ):
                self.assertNotIn(text, s, 'TravelDoors.luau' + "/" + base.name)
        self.assertEqual((BETA / 'TravelDoors.luau').read_text(encoding='utf-8'), (MAP / 'TravelDoors.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
