"""Map audit pass 49 round 14: A named safe spot under a roof passed the floor check and trapped the player. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass49Round14(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'FallSave.luau').read_text(encoding='utf-8')
            for text in (
                'local HEADROOM_BOX = Vector3.new(2.5, 5.6, 2.5)',
                'local function hasHeadroom(topY: number, x: number, z: number, character): boolean',
                'if not hasHeadroom(top, pos.X, pos.Z, character) then',
            ):
                self.assertIn(text, s, 'FallSave.luau' + "/" + base.name)
            for text in (
            ):
                self.assertNotIn(text, s, 'FallSave.luau' + "/" + base.name)
        self.assertEqual((BETA / 'FallSave.luau').read_text(encoding='utf-8'), (MAP / 'FallSave.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
