"""Map audit pass 53 round 01: CuttingControl accepted any player, so a normal player could run owner-only probes. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass53Round01(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'CuttingHouse.luau').read_text(encoding='utf-8')
            self.assertIn('local function probeAllowed(who)', s, "CuttingHouse.luau" + "/" + base.name)
            self.assertIn('return who ~= nil and type(Config.devAllow) == "table" and Config.devAllow[who.UserId] == true', s, "CuttingHouse.luau" + "/" + base.name)
            self.assertIn('if gateWho and not probeAllowed(gateWho) then', s, "CuttingHouse.luau" + "/" + base.name)
            self.assertIn('return false, "not allowed"', s, "CuttingHouse.luau" + "/" + base.name)
        pass  # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.


if __name__ == '__main__':
    unittest.main()
