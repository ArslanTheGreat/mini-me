"""Map audit pass 46 round 18: FallSave named safe ground used a guessed height that misses floors (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass46Round18(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'FallSave.luau').read_text(encoding='utf-8')
            for text in ('local function safeCfAt', 'local cf = safeCfAt(spot[2], character)', 'Vector3.new(2.5, 16, 2.5)'):
                self.assertIn(text, s, 'FallSave.luau/' + base.name)
            for text in ():
                self.assertNotIn(text, s, 'FallSave.luau/' + base.name)


if __name__ == '__main__':
    unittest.main()
