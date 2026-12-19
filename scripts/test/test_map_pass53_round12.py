"""Map audit pass 53 round 12: TravelDoors travel() accepted any Instance player, not only a real Player. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass53Round12(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'TravelDoors.luau').read_text(encoding='utf-8')
            self.assertIn('-- Pass 53: only a real Player can travel.', s, 'TravelDoors.luau' + "/" + base.name)
            a = s.index('local function travel(')
            block = s[a:s.index('local now = os.clock()', a)]
            self.assertIn('if not player:IsA("Player") then', block, 'TravelDoors.luau' + "/" + base.name)
            self.assertIn('if type(door.key) ~= "string" or type(Places[door.key]) ~= "number" or type(door.name) ~= "string" then', block, 'TravelDoors.luau' + "/" + base.name)
        self.assertEqual((BETA / 'TravelDoors.luau').read_text(encoding='utf-8'), (MAP / 'TravelDoors.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
