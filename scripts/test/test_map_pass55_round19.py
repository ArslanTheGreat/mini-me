"""Map audit pass 55 round 19: Hoverboard.unequip restored raw saved walk and jump values before dropBoard, so a corrupt record wrote non-finite values first. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
MAPC = ROOT / 'projects/hidden-gems/Client'
import unittest


class MapPass55Round19(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'Hoverboard.luau').read_text(encoding="utf-8")
            a = s.index('function Board.unequip(player)')
            block = s[a:s.index('function Board.toggle(player)', a)]
            self.assertIn('hum.WalkSpeed = finitePositive(r.base, finitePositive(Config.walkSpeed, 18))', block, 'Hoverboard.luau' + "/" + base.name)
            self.assertIn('hum.JumpPower = finitePositive(r.jumpPower, 50)', block, 'Hoverboard.luau' + "/" + base.name)
            self.assertNotIn('hum.WalkSpeed = r.base or Config.walkSpeed or 18', block, 'Hoverboard.luau' + "/" + base.name)
            self.assertNotIn('hum.JumpPower = r.jumpPower', block, 'Hoverboard.luau' + "/" + base.name)
        self.assertEqual((BETA / 'Hoverboard.luau').read_bytes(), (MAP / 'Hoverboard.luau').read_bytes(), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
