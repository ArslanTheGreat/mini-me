"""Map audit pass 48 round 16: TravelDoors finish kept the cooldown after a refused or settled attempt (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass48Round16(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'TravelDoors.luau').read_text(encoding='utf-8')
            for text in (
                'Pass 48: a refused or settled attempt left the cooldown running',
                'lastTry[player] = nil\n\tplayer:SetAttribute("BETA_TravelState", "refused")',
            ):
                self.assertIn(text, s, 'TravelDoors.luau/' + base.name)
            for text in (
            ):
                self.assertNotIn(text, s, 'TravelDoors.luau/' + base.name)
        self.assertEqual((BETA / 'TravelDoors.luau').read_text(encoding='utf-8'), (MAP / 'TravelDoors.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
