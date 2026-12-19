"""Map audit pass 53 round 15: The carved sign read prompt had no per-player cooldown, so repeated presses spammed toast and sign state. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass53Round15(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'Clutter.luau').read_text(encoding='utf-8')
            self.assertIn('local signReadAt = {}', s, "Clutter.luau" + "/" + base.name)
            self.assertIn('if signReadAt[player] and now - signReadAt[player] < 0.5 then', s, "Clutter.luau" + "/" + base.name)
            self.assertIn('signReadAt[player] = now', s, "Clutter.luau" + "/" + base.name)
        self.assertEqual((BETA / 'Clutter.luau').read_text(encoding='utf-8'), (MAP / 'Clutter.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
