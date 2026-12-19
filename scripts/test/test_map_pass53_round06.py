"""Map audit pass 53 round 06: CuttingControl Bond used tostring(arg) with no type or pattern check, so bad ids reached Cards.addBond. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass53Round06(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'CuttingHouse.luau').read_text(encoding='utf-8')
            self.assertIn('local id = if arg == nil then "tove" elseif type(arg) == "string" then arg else nil', s, "CuttingHouse.luau" + "/" + base.name)
            self.assertIn('if not id or #id < 1 or #id > 32 or not string.match(id, "^[%w_]+$") then', s, "CuttingHouse.luau" + "/" + base.name)
            self.assertIn('return false, "bad id"', s, "CuttingHouse.luau" + "/" + base.name)
            self.assertNotIn('local id = tostring(arg or "tove")', s, "CuttingHouse.luau" + "/" + base.name)
        self.assertEqual((BETA / 'CuttingHouse.luau').read_text(encoding='utf-8'), (MAP / 'CuttingHouse.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
