"""Map audit pass 53 round 02: CuttingControl probes had no rate limit, so repeated calls could spam saves and currency grants. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass53Round02(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'CuttingHouse.luau').read_text(encoding='utf-8')
            self.assertIn('local PROBE_COOLDOWN = 0.25', s, "CuttingHouse.luau" + "/" + base.name)
            self.assertIn('local probeAt = {}', s, "CuttingHouse.luau" + "/" + base.name)
            self.assertIn('if probeAt[gateWho] and now - probeAt[gateWho] < PROBE_COOLDOWN then', s, "CuttingHouse.luau" + "/" + base.name)
            self.assertIn('return false, "too fast"', s, "CuttingHouse.luau" + "/" + base.name)
            self.assertIn('probeAt[gateWho] = now', s, "CuttingHouse.luau" + "/" + base.name)
        self.assertEqual((BETA / 'CuttingHouse.luau').read_text(encoding='utf-8'), (MAP / 'CuttingHouse.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
