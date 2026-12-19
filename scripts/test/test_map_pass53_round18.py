"""Map audit pass 53 round 18: The Save ClientReady remote printed on every client fire, so a client could spam Output and logs. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass53Round18(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'Save.luau').read_text(encoding='utf-8')
            self.assertIn('local readySeen = setmetatable({}, { __mode = "k" })', s, "Save.luau" + "/" + base.name)
            self.assertIn('if readySeen[player] then', s, "Save.luau" + "/" + base.name)
            self.assertIn('readySeen[player] = true', s, "Save.luau" + "/" + base.name)
        pass  # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.


if __name__ == '__main__':
    unittest.main()
