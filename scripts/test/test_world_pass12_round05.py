"""World pass 12 round 5: FindGround ground check ignores the plinth itself.

Fresh fault: solidGroundAt for each find plinth excluded only the new folder, so the plinth part
under the probe counted as ground and every plinth reported grounded even over open air.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "FindGround.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "FindGround.luau"


class T(unittest.TestCase):
    def test_plinth_ground_check_excludes_plinth(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("-- measure: is there ground within one stud"):s.index("-- and the mine floor")]
            check = "if solidGroundAt(plinth.Position, plinth.Position.Y - 0.4, 1.0, { folder, plinth }) then"
            self.assertIn(check, block, str(p))
            self.assertNotIn("solidGroundAt(plinth.Position, plinth.Position.Y + 1.1, 1.2, { folder })", block, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
