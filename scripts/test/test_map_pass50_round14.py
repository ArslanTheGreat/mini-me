"""Map audit pass 50 round 14: The door sign CanvasSize was fixed at 500x100 while the plate face is 5.8 x 1.1, distorting the door name aspect. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass50Round14(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'TravelDoors.luau').read_text(encoding='utf-8')
            for text in (
                'face.CanvasSize = Vector2.new(math.round(sign.Size.X * 100), math.round(sign.Size.Y * 100))',
            ):
                self.assertIn(text, s, 'TravelDoors.luau' + "/" + base.name)
            for text in (
                'face.CanvasSize = Vector2.new(500, 100)',
            ):
                self.assertNotIn(text, s, 'TravelDoors.luau' + "/" + base.name)
        self.assertEqual((BETA / 'TravelDoors.luau').read_text(encoding='utf-8'), (MAP / 'TravelDoors.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
