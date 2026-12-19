"""Map audit pass 54 round 01: Hoverboard read Config.boardSpeed without a finite positive guard, so a NaN or non-positive value became the rider WalkSpeed. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
MAPC = ROOT / 'projects/hidden-gems/Client'
import unittest


class MapPass54Round01(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'Hoverboard.luau').read_text(encoding="utf-8")
            self.assertIn('local function finitePositive(value, fallback)', s, "Hoverboard.luau" + "/" + base.name)
            self.assertIn('local BOARD_SPEED = finitePositive(Config.boardSpeed, 34)', s, "Hoverboard.luau" + "/" + base.name)
            self.assertNotIn('local BOARD_SPEED = Config.boardSpeed or 34', s, "Hoverboard.luau" + "/" + base.name)
        self.assertEqual((BETA / 'Hoverboard.luau').read_bytes(), (MAP / 'Hoverboard.luau').read_bytes(), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
