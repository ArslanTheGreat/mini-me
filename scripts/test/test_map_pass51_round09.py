"""Map audit pass 51 round 09: Hidden cliff-garden moss crowns kept CanCollide, CanQuery and CanTouch on, leaving invisible colliders on the cliff. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass51Round09(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'RusticShapes.luau').read_text(encoding='utf-8')
            start = s.index('local function guardCliffGardens()')
            end = s.index('local function part(', start)
            block = s[start:end]
            for text in ('d.CanCollide = false', 'd.CanQuery = false', 'd.CanTouch = false'):
                self.assertIn(text, block, 'RusticShapes.luau' + "/" + base.name)
        self.assertEqual((BETA / 'RusticShapes.luau').read_text(encoding='utf-8'), (MAP / 'RusticShapes.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
