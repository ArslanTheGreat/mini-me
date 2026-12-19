"""Map audit pass 53 round 19: The Hoverboard remote did not validate the player or action and did not gate the owner before Toggle and State. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass53Round19(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'Hoverboard.luau').read_text(encoding='utf-8')
            self.assertIn('if not Board.isOwner(player) then', s, "Hoverboard.luau" + "/" + base.name)
            self.assertIn('if type(action) ~= "string" then', s, "Hoverboard.luau" + "/" + base.name)
            self.assertIn('local boardAt = setmetatable({}, { __mode = "k" })', s, "Hoverboard.luau" + "/" + base.name)
        self.assertEqual((BETA / 'Hoverboard.luau').read_text(encoding='utf-8'), (MAP / 'Hoverboard.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
