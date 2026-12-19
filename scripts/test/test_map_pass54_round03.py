"""Map audit pass 54 round 03: Hoverboard.equip returned already riding on a stale record after a character swap instead of dropping the old board. (TEST ONLY)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / 'projects/hidden-gems-beta/src/server'
MAP = ROOT / 'projects/hidden-gems/Server'
MAPC = ROOT / 'projects/hidden-gems/Client'
import unittest


class MapPass54Round03(unittest.TestCase):
    def test_fix(self):
        for base in (BETA, MAP):
            s = (base / 'Hoverboard.luau').read_text(encoding="utf-8")
            self.assertIn('local existing = riding[player]', s, "Hoverboard.luau" + "/" + base.name)
            self.assertIn('if existing.character == c then', s, "Hoverboard.luau" + "/" + base.name)
            self.assertIn('dropBoard(player)', s, "Hoverboard.luau" + "/" + base.name)
            a = s.index('function Board.equip(player)')
            block = s[a:s.index('function Board.unequip(player)', a)]
            self.assertIn('local existing = riding[player]', block, "Hoverboard.luau" + "/" + base.name)
            self.assertIn('if existing.character == c then', block, "Hoverboard.luau" + "/" + base.name)
            self.assertIn('dropBoard(player)', block, "Hoverboard.luau" + "/" + base.name)
        self.assertEqual((BETA / 'Hoverboard.luau').read_bytes(), (MAP / 'Hoverboard.luau').read_bytes(), 'BETA/map copies differ')


if __name__ == '__main__':
    unittest.main()
