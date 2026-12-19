"""Map audit pass 53 round 04: CuttingControl GiveShards passed tonumber(arg) straight to Wallet.add, so negative, NaN, huge or fractional values could grant bad currency. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass53Round04(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'CuttingHouse.luau').read_text(encoding='utf-8')
            self.assertIn('if type(arg) ~= "number" or arg ~= arg or arg == math.huge or arg == -math.huge or arg ~= math.floor(arg) or arg < 1 or arg > 10000 then', s, "CuttingHouse.luau" + "/" + base.name)
            self.assertIn('return false, "bad amount"', s, "CuttingHouse.luau" + "/" + base.name)
            self.assertIn('local n = 100', s, "CuttingHouse.luau" + "/" + base.name)
            self.assertNotIn('local n = tonumber(arg) or 100', s, "CuttingHouse.luau" + "/" + base.name)
        self.assertEqual((BETA / 'CuttingHouse.luau').read_text(encoding='utf-8'), (MAP / 'CuttingHouse.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
