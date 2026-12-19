"""Map audit pass 46 round 15: ServerGuard fall-out watcher stopped after 20 seconds (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass46Round15(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'ServerGuard.luau').read_text(encoding='utf-8')
            for text in ('while char.Parent do',):
                self.assertIn(text, s, 'ServerGuard.luau/' + base.name)
            for text in ('while checked < 40 do',):
                self.assertNotIn(text, s, 'ServerGuard.luau/' + base.name)


if __name__ == '__main__':
    unittest.main()
