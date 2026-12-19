"""Map audit pass 54 round 02: Hoverboard.equip did not check the root BasePart class or finite positive Health before mounting. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
MAPC = ROOT / 'projects/hidden-gems/Client'
import unittest


class MapPass54Round02(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'Hoverboard.luau').read_text(encoding="utf-8")
            self.assertIn('if not hr or not hum or not hr:IsA("BasePart") then', s, "Hoverboard.luau" + "/" + base.name)
            self.assertIn('local health = hum.Health', s, "Hoverboard.luau" + "/" + base.name)
            self.assertIn('if type(health) ~= "number" or health ~= health or health <= 0 then', s, "Hoverboard.luau" + "/" + base.name)
            a = s.index('function Board.equip(player)')
            block = s[a:s.index('function Board.unequip(player)', a)]
            self.assertIn('if not hr or not hum or not hr:IsA("BasePart") then', block, "Hoverboard.luau" + "/" + base.name)
            self.assertIn('local health = hum.Health', block, "Hoverboard.luau" + "/" + base.name)
            self.assertIn('if type(health) ~= "number" or health ~= health or health <= 0 then', block, "Hoverboard.luau" + "/" + base.name)
        self.assertEqual((BETA / 'Hoverboard.luau').read_bytes(), (MAP / 'Hoverboard.luau').read_bytes(), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
