"""Map audit pass 47 round 18: FallSave named safe spots had no bough deck, hollow or lookout entry (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass47Round18(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'FallSave.luau').read_text(encoding='utf-8')
            for text in (
                '{ "the bough deck", Vector3.new(4160, 34, 786) },',
                '{ "the hollow", Vector3.new(4160, 34, 779) },',
                '{ "the lookout", Vector3.new(4160, 41, 762) },',
            ):
                self.assertIn(text, s, 'FallSave.luau/' + base.name)
            for text in (
            ):
                self.assertNotIn(text, s, 'FallSave.luau/' + base.name)


if __name__ == '__main__':
    unittest.main()
