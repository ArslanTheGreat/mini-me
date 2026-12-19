"""Map audit pass 55 round 13: Ride clear returned clear for skates, bike and reli-bike when the ahead ray found no ground, so they drove off a missing deck or step. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
MAPC = ROOT / 'projects/hidden-gems/Client'
import unittest


class MapPass55Round13(unittest.TestCase):
    def test_fix(self):
        for base in (MAP if 'Ride.luau' == "Ride.luau" else MAPC,):
            s = (base / 'Ride.luau').read_text(encoding="utf-8")
            a = s.index('local function clear(ch, hum, s)')
            block = s[a:s.index('local function restore(player)', a)]
            self.assertIn('elseif s.kind == "board" then\n\t\treturn false, "no ground ahead"\n\telse\n\t\treturn false, "no ground ahead"\n\tend', block, 'Ride.luau' + "/" + base.name)
        self.assertTrue((MAP / 'Ride.luau').is_file(), 'origin BETA Ride.luau landed; map Ride.luau keeps pass 54/55 fixes')


if __name__ == '__main__':
    unittest.main()
