"""Map audit pass 47 round 17: FallSave named safe spots had no first or second tree deck entry (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass47Round17(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'FallSave.luau').read_text(encoding='utf-8')
            for text in (
                '{ "the first tree deck", Vector3.new(4124, 23, 786) },',
                '{ "the second tree deck", Vector3.new(4141, 23, 786) },',
            ):
                self.assertIn(text, s, 'FallSave.luau/' + base.name)
            for text in (
            ):
                self.assertNotIn(text, s, 'FallSave.luau/' + base.name)


if __name__ == '__main__':
    unittest.main()
