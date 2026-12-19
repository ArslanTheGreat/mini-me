"""Map audit pass 49 round 20: rescue checked only ground and could move a player into a spot whose headroom was blocked. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass49Round20(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'FallSave.luau').read_text(encoding='utf-8')
            for text in (
                'local function spotUsable(cf: CFrame, character): boolean',
                'if not spotUsable(rec.cf, character) then',
            ):
                self.assertIn(text, s, 'FallSave.luau' + "/" + base.name)
            for text in (
                'if not hasGround(rec.cf, character) then',
            ):
                self.assertNotIn(text, s, 'FallSave.luau' + "/" + base.name)
        self.assertEqual((BETA / 'FallSave.luau').read_text(encoding='utf-8'), (MAP / 'FallSave.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
