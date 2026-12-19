"""Map audit pass 55 round 20: Hoverboard.equip built the board from a root CFrame with non-finite position, creating NaN deck parts. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
MAPC = ROOT / 'projects/hidden-gems/Client'
import unittest


class MapPass55Round20(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'Hoverboard.luau').read_text(encoding="utf-8")
            self.assertIn('local function finiteCFrame(cf)', s, 'Hoverboard.luau' + "/" + base.name)
            a = s.index('function Board.equip(player)')
            block = s[a:s.index('function Board.unequip(player)', a)]
            self.assertIn('if not finiteCFrame(hr.CFrame) then\n\t\treturn false, "no character"\n\tend', block, 'Hoverboard.luau' + "/" + base.name)
        self.assertEqual((BETA / 'Hoverboard.luau').read_bytes(), (MAP / 'Hoverboard.luau').read_bytes(), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
