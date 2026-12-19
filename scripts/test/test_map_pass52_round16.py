"""Map audit pass 52 round 16: CuttingHouse control probes read Players:GetPlayers()[1] and indexed who.Character with zero players, so a fresh server probe could throw on nil. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass52Round16(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'CuttingHouse.luau').read_text(encoding='utf-8')
            for text in (
                'local function probeWho(who)',
                'local who = probeWho(player)',
                'if not who then return false, "no player" end',
            ):
                self.assertIn(text, s, 'CuttingHouse.luau' + "/" + base.name)
            for text in (
                'local who = player or game:GetService("Players"):GetPlayers()[1]',
            ):
                self.assertNotIn(text, s, 'CuttingHouse.luau' + "/" + base.name)
            self.assertGreaterEqual(s.count('if not who then return false, "no player" end'), 8, 'CuttingHouse.luau' + "/" + base.name)
        self.assertEqual((BETA / 'CuttingHouse.luau').read_text(encoding='utf-8'), (MAP / 'CuttingHouse.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
