"""Map audit pass 53 round 16: CuttingControl LooseCore used tostring(arg) with no type or pattern check before calling looseCore. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass53Round16(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'CuttingHouse.luau').read_text(encoding='utf-8')
            self.assertIn('local kind = if arg == nil then "timber" elseif type(arg) == "string" then arg else nil', s, "CuttingHouse.luau" + "/" + base.name)
            self.assertIn('if not kind or #kind < 1 or #kind > 32 or not string.match(kind, "^[%w_]+$") then', s, "CuttingHouse.luau" + "/" + base.name)
            self.assertIn('return false, "bad kind"', s, "CuttingHouse.luau" + "/" + base.name)
            self.assertNotIn('looseCore(who, tostring(arg or "timber"))', s, "CuttingHouse.luau" + "/" + base.name)
        self.assertEqual((BETA / 'CuttingHouse.luau').read_text(encoding='utf-8'), (MAP / 'CuttingHouse.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
