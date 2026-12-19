"""Map audit pass 54 round 11: CharacterAdded cleared the ride tables without calling Ride.drop, missing the board destroy, restore and attributes, and existing players were not watched. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
MAPC = ROOT / 'projects/hidden-gems/Client'
import unittest


class MapPass54Round11(unittest.TestCase):
    def test_fix(self):
        for base in (MAP,):
            s = (base / 'Ride.luau').read_text(encoding='utf-8')
            for x in (
                'local function watchPlayer(player)',
                'player.CharacterAdded:Connect(function()',
                'Ride.drop(player)',
                'lastAsk[player] = nil',
                'for _, player in ipairs(Players:GetPlayers()) do',
                'Players.PlayerAdded:Connect(watchPlayer)',
            ):
                self.assertIn(x, s, 'Ride.luau' + "/" + str(base))
            self.assertNotIn('\t\t\tmodels[player] = nil\n\t\t\tworn[player] = nil', s, 'Ride.luau' + "/" + str(base))
        self.assertTrue((MAP / 'Ride.luau').is_file(), 'origin BETA Ride.luau landed; map Ride.luau keeps pass 54/55 fixes')


if __name__ == '__main__':
    unittest.main()
