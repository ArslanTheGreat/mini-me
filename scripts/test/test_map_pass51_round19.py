"""Map audit pass 51 round 19: The thin pulley post at the first deck landing mouth was collidable and snagged the climb path. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass51Round19(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'Clutter.luau').read_text(encoding='utf-8')
            for text in (
                'Vector3.new(0.2, 3.0, 0.2), C.beam, M.Wood, false',
            ):
                self.assertIn(text, s, 'Clutter.luau' + "/" + base.name)
            for text in (
                'Vector3.new(0.2, 3.0, 0.2), C.beam, M.Wood, true',
            ):
                self.assertNotIn(text, s, 'Clutter.luau' + "/" + base.name)
        pass  # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.


if __name__ == '__main__':
    unittest.main()
