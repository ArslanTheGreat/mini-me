"""Map audit pass 50 round 17: An adopted legacy sign face could keep a stale SizingMode and ignore the new canvas. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass50Round17(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'TravelDoors.luau').read_text(encoding='utf-8')
            for text in (
                'face.SizingMode = Enum.SurfaceGuiSizingMode.FixedSize',
            ):
                self.assertIn(text, s, 'TravelDoors.luau' + "/" + base.name)
            for text in (
            ):
                self.assertNotIn(text, s, 'TravelDoors.luau' + "/" + base.name)
        self.assertEqual((BETA / 'TravelDoors.luau').read_text(encoding='utf-8'), (MAP / 'TravelDoors.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
