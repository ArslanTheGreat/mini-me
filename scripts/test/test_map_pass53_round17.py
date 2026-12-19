"""Map audit pass 53 round 17: TravelDoors travel() did not check that the player is still in Players before starting a save and teleport. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass53Round17(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'TravelDoors.luau').read_text(encoding='utf-8')
            self.assertIn('-- Pass 53: a player who left cannot start a save and teleport.', s, "TravelDoors.luau" + "/" + base.name)
            self.assertIn('if player.Parent ~= Players then', s, "TravelDoors.luau" + "/" + base.name)
            block = s[s.index('local function travel('):s.index("local function startPortalLoop", s.index('local function travel('))]
            self.assertIn('if player.Parent ~= Players then', block, "TravelDoors.luau" + "/" + base.name)
        self.assertEqual((BETA / 'TravelDoors.luau').read_text(encoding='utf-8'), (MAP / 'TravelDoors.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
