"""Map audit pass 50 round 07: The claim board CanvasSize was fixed at 640x320, so a thin or wide board stretched the text aspect. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass50Round07(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'Claim.luau').read_text(encoding='utf-8')
            for text in (
                'local canvasH = 320',
                'gui.CanvasSize = Vector2.new(math.round(canvasH * b.Size.X / math.max(b.Size.Y, 0.1)), canvasH)',
            ):
                self.assertIn(text, s, 'Claim.luau' + "/" + base.name)
            for text in (
                'gui.CanvasSize = Vector2.new(640, 320)',
            ):
                self.assertNotIn(text, s, 'Claim.luau' + "/" + base.name)
        self.assertEqual((BETA / 'Claim.luau').read_text(encoding='utf-8'), (MAP / 'Claim.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
