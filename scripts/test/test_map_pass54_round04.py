"""Map audit pass 54 round 04: Hoverboard.equip did not connect Humanoid.Died, so a rider who died stayed on the board until respawn. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
MAPC = ROOT / 'projects/hidden-gems/Client'
import unittest


class MapPass54Round04(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'Hoverboard.luau').read_text(encoding="utf-8")
            self.assertIn('local diedConn = nil', s, "Hoverboard.luau" + "/" + base.name)
            self.assertIn('hum.Died:Connect(function()', s, "Hoverboard.luau" + "/" + base.name)
            self.assertIn('if r and r.character == c then', s, "Hoverboard.luau" + "/" + base.name)
            self.assertIn('character = c,', s, "Hoverboard.luau" + "/" + base.name)
            self.assertIn('diedConn = diedConn,', s, "Hoverboard.luau" + "/" + base.name)
            a = s.index('function Board.equip(player)')
            block = s[a:s.index('function Board.unequip(player)', a)]
            self.assertIn('local diedConn = nil', block, "Hoverboard.luau" + "/" + base.name)
            self.assertIn('hum.Died:Connect(function()', block, "Hoverboard.luau" + "/" + base.name)
            self.assertIn('if r and r.character == c then', block, "Hoverboard.luau" + "/" + base.name)
            self.assertIn('character = c,', block, "Hoverboard.luau" + "/" + base.name)
            self.assertIn('diedConn = diedConn,', block, "Hoverboard.luau" + "/" + base.name)
        self.assertEqual((BETA / 'Hoverboard.luau').read_bytes(), (MAP / 'Hoverboard.luau').read_bytes(), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
