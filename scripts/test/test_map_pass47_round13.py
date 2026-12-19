"""Map audit pass 47 round 13: FallSave safeCfAt accepted a collidable roof up to 8 studs overhead as the floor under a named spot (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass47Round13(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'FallSave.luau').read_text(encoding='utf-8')
            for text in (
                'if at <= pos.Y + 3 and (not top or at > top) then',
            ):
                self.assertIn(text, s, 'FallSave.luau/' + base.name)
            for text in (
                'at <= pos.Y + 8',
            ):
                self.assertNotIn(text, s, 'FallSave.luau/' + base.name)


if __name__ == '__main__':
    unittest.main()
