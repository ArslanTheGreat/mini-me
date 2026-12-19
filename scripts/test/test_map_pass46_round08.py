"""Map audit pass 46 round 08: HoleGrid 12x12 slab on a 4 grid cell covered beyond the hole (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass46Round08(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'HoleGrid.luau').read_text(encoding='utf-8')
            for text in ('p.Size = Vector3.new(4, 1, 4)',):
                self.assertIn(text, s, 'HoleGrid.luau/' + base.name)
            for text in ('Vector3.new(12, 1, 12)',):
                self.assertNotIn(text, s, 'HoleGrid.luau/' + base.name)


if __name__ == '__main__':
    unittest.main()
