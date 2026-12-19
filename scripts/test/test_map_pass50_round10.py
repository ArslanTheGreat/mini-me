"""Map audit pass 50 round 10: The claim board surface stayed light-influenced and went dark at night. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass50Round10(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'Claim.luau').read_text(encoding='utf-8')
            for text in (
                'gui.CanvasSize = Vector2.new(math.round(canvasH * b.Size.X / math.max(b.Size.Y, 0.1)), canvasH)',
                'gui.LightInfluence = 0',
            ):
                self.assertIn(text, s, 'Claim.luau' + "/" + base.name)
            for text in (
            ):
                self.assertNotIn(text, s, 'Claim.luau' + "/" + base.name)
        self.assertEqual((BETA / 'Claim.luau').read_text(encoding='utf-8'), (MAP / 'Claim.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
