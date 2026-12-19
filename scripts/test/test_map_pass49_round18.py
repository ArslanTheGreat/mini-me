"""Map audit pass 49 round 18: An off-map spot such as 0,0,0 during a save load was remembered as ground. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass49Round18(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'FallSave.luau').read_text(encoding='utf-8')
            for text in (
                'local function inWorldBounds(pos: Vector3): boolean',
                'if top and inWorldBounds(Vector3.new(root.Position.X, top, root.Position.Z)) then',
            ):
                self.assertIn(text, s, 'FallSave.luau' + "/" + base.name)
            for text in (
            ):
                self.assertNotIn(text, s, 'FallSave.luau' + "/" + base.name)
        self.assertEqual((BETA / 'FallSave.luau').read_text(encoding='utf-8'), (MAP / 'FallSave.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
