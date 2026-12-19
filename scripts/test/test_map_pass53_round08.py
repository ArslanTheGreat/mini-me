"""Map audit pass 53 round 08: ClaimControl hooks always acted for Players:GetPlayers()[1], so a normal first player could be claimed or simulated for. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass53Round08(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'Claim.luau').read_text(encoding='utf-8')
            self.assertIn('local function controlPlayer()', s, "Claim.luau" + "/" + base.name)
            self.assertIn('if type(Config.devAllow) == "table" and Config.devAllow[p.UserId] == true then', s, "Claim.luau" + "/" + base.name)
            self.assertIn('local player = controlPlayer()', s, "Claim.luau" + "/" + base.name)
            self.assertNotIn('local player = Players:GetPlayers()[1]', s, "Claim.luau" + "/" + base.name)
            self.assertGreaterEqual(s.count('local player = controlPlayer()'), 4, "Claim.luau" + "/" + base.name)
        self.assertEqual((BETA / 'Claim.luau').read_text(encoding='utf-8'), (MAP / 'Claim.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
