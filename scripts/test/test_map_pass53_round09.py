"""Map audit pass 53 round 09: ClaimControl hooks had no rate limit, so repeated invocation could spam Pay, Simulate and Claim. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass53Round09(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'Claim.luau').read_text(encoding='utf-8')
            self.assertIn('local controlAt = 0', s, "Claim.luau" + "/" + base.name)
            self.assertIn('local function controlReady()', s, "Claim.luau" + "/" + base.name)
            self.assertIn('if now - controlAt < 0.25 then', s, "Claim.luau" + "/" + base.name)
            self.assertIn('if not controlReady() then return "too fast" end', s, "Claim.luau" + "/" + base.name)
            self.assertGreaterEqual(s.count('if not controlReady() then return "too fast" end'), 5, "Claim.luau" + "/" + base.name)
        self.assertEqual((BETA / 'Claim.luau').read_text(encoding='utf-8'), (MAP / 'Claim.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
