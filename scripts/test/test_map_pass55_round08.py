"""Map audit pass 55 round 08: Ride.toggle added the raw Config gap to the pace clock, so a NaN or negative gap broke the repeat-press guard. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
MAPC = ROOT / 'projects/hidden-gems/Client'
import unittest


class MapPass55Round08(unittest.TestCase):
    def test_fix(self):
        for base in (MAP if 'Ride.luau' == "Ride.luau" else MAPC,):
            s = (base / 'Ride.luau').read_text(encoding="utf-8")
            a = s.index('function Ride.toggle(player, id)')
            block = s[a:s.index('function Ride.state(player)', a)]
            self.assertIn('local gap = math.max(0, finiteNumber(R.gap, 0.4))', block, 'Ride.luau' + "/" + base.name)
            self.assertIn('lastAsk[player] = now + gap', block, 'Ride.luau' + "/" + base.name)
            self.assertNotIn('lastAsk[player] = now + R.gap', block, 'Ride.luau' + "/" + base.name)
        self.assertTrue((MAP / 'Ride.luau').is_file(), 'origin BETA Ride.luau landed; map Ride.luau keeps pass 54/55 fixes')


if __name__ == '__main__':
    unittest.main()
