"""Map audit pass 53 round 07: The Cutting House cut prompt called CuttingHouse.cut with no per-player click cooldown or player type guard. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
import unittest


class MapPass53Round07(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'CuttingHouse.luau').read_text(encoding='utf-8')
            self.assertIn('local cutAt = {}', s, "CuttingHouse.luau" + "/" + base.name)
            self.assertIn('if cutAt[player] and now - cutAt[player] < cutHold then', s, "CuttingHouse.luau" + "/" + base.name)
            self.assertIn('cutAt[player] = now', s, "CuttingHouse.luau" + "/" + base.name)
            self.assertNotIn('prompt.Triggered:Connect(function(player)\\n\\t\\tlocal ok = CuttingHouse.cut(player)', s, "CuttingHouse.luau" + "/" + base.name)
        self.assertEqual((BETA / 'CuttingHouse.luau').read_text(encoding='utf-8'), (MAP / 'CuttingHouse.luau').read_text(encoding='utf-8'), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
