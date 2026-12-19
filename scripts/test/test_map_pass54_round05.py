"""Map audit pass 54 round 05: Hoverboard.dropBoard did not disconnect Died or restore the saved WalkSpeed and JumpPower when called outside unequip. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
MAPC = ROOT / 'projects/hidden-gems/Client'
import unittest


class MapPass54Round05(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'Hoverboard.luau').read_text(encoding="utf-8")
            self.assertIn('if r.diedConn then', s, "Hoverboard.luau" + "/" + base.name)
            self.assertIn('r.diedConn:Disconnect()', s, "Hoverboard.luau" + "/" + base.name)
            self.assertIn('hum.WalkSpeed = finitePositive(r.base, finitePositive(Config.walkSpeed, 18))', s, "Hoverboard.luau" + "/" + base.name)
            self.assertIn('hum.JumpPower = finitePositive(r.jumpPower, 50)', s, "Hoverboard.luau" + "/" + base.name)
            a = s.index('local function dropBoard(player)')
            block = s[a:s.index('function Board.equip(player)', a)]
            self.assertIn('if r.diedConn then', block, "Hoverboard.luau" + "/" + base.name)
            self.assertIn('r.diedConn:Disconnect()', block, "Hoverboard.luau" + "/" + base.name)
            self.assertIn('hum.WalkSpeed = finitePositive(r.base, finitePositive(Config.walkSpeed, 18))', block, "Hoverboard.luau" + "/" + base.name)
            self.assertIn('hum.JumpPower = finitePositive(r.jumpPower, 50)', block, "Hoverboard.luau" + "/" + base.name)
        self.assertEqual((BETA / 'Hoverboard.luau').read_bytes(), (MAP / 'Hoverboard.luau').read_bytes(), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
