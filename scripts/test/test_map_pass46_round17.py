"""Map audit pass 46 round 17: FallSave remembered ground with a ray that misses CanQuery=false floors (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass46Round17(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'FallSave.luau').read_text(encoding='utf-8')
            for text in ('local standing = workspace:GetPartBoundsInBox', 'local up = p.CFrame.UpVector'):
                self.assertIn(text, s, 'FallSave.luau/' + base.name)
            for text in ('local hit = workspace:Raycast(root.Position, Vector3.new(0, -REACH, 0), params)',):
                self.assertNotIn(text, s, 'FallSave.luau/' + base.name)


if __name__ == '__main__':
    unittest.main()
