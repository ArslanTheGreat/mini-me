"""Map audit pass 53 round 14: The travel door prompt handler passed any value to travel() with no player type guard. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass53Round14(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'TravelDoors.luau').read_text(encoding='utf-8')
            self.assertIn('prompt.Triggered:Connect(function(player)\n\t\t\t\tif typeof(player) ~= "Instance" or not player:IsA("Player") then\n\t\t\t\t\treturn\n\t\t\t\tend\n\t\t\t\ttravel(player, door)', s, "TravelDoors.luau" + "/" + base.name)
        self.assertEqual((BETA / 'TravelDoors.luau').read_text(encoding='utf-8'), (MAP / 'TravelDoors.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
