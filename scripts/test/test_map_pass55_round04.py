"""Map audit pass 55 round 04: Ride.mount saved raw JumpPower and restore wrote WALK instead of the saved base walk, so skates and mounts lost a finite base walk after dismount. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
MAPC = ROOT / 'projects/hidden-gems/Client'
import unittest


class MapPass55Round04(unittest.TestCase):
    def test_fix(self):
        for base in (MAP if 'Ride.luau' == "Ride.luau" else MAPC,):
            s = (base / 'Ride.luau').read_text(encoding="utf-8")
            self.assertIn('jump[player] = { walk = finiteNumber(hum.WalkSpeed, WALK) }', s, 'Ride.luau' + "/" + base.name)
            self.assertIn('walk = finiteNumber(hum.WalkSpeed, WALK)', s, 'Ride.luau' + "/" + base.name)
            a = s.index('local function restore(player)')
            block = s[a:s.index('function Ride.drop(player)', a)]
            self.assertIn('local savedWalk = WALK', block, 'Ride.luau' + "/" + base.name)
            self.assertIn('savedWalk = finiteNumber(saved.walk, WALK)', block, 'Ride.luau' + "/" + base.name)
            self.assertIn('hum.WalkSpeed = savedWalk', block, 'Ride.luau' + "/" + base.name)
            self.assertNotIn('hum.WalkSpeed = WALK\n\tlocal saved = jump[player]', block, 'Ride.luau' + "/" + base.name)
        self.assertTrue((MAP / 'Ride.luau').is_file(), 'origin BETA Ride.luau landed; map Ride.luau keeps pass 54/55 fixes')


if __name__ == '__main__':
    unittest.main()
