"""Map audit pass 37 round 15: Board.unequip rejects non-Player Instance."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/Hoverboard.luau"
M = ROOT / "projects/hidden-gems/Server/Hoverboard.luau"


class MapPass37Round15(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn('if typeof(player) == "Instance" and not player:IsA("Player") then\n\t\treturn false, "not riding"\n\tend', s, str(p))
            self.assertLess(s.index('if typeof(player) == "Instance" and not player:IsA("Player") then\n\t\treturn false, "not riding"\n\tend'), s.rindex('if typeof(player) ~= "Instance" then'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
