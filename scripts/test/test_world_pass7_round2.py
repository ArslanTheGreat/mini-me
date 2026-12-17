"""World pass 7 round 2: FindGround lips and seam ledge must be CanTouch=false like the steps."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "FindGround.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "FindGround.luau"

class T(unittest.TestCase):
    def test_generated_parts_do_not_touch(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            lip = s[s.index('local lip = Instance.new("Part")'):]
            lip = lip[:lip.index("lip.Parent = folder")]
            self.assertIn("lip.CanTouch = false", lip, str(p))
            self.assertNotIn("lip.CanTouch = true", lip, str(p))
            ledge = s[s.index('local ledge = Instance.new("Part")'):]
            ledge = ledge[:ledge.index("ledge.Parent = folder")]
            self.assertIn("ledge.CanTouch = false", ledge, str(p))
            self.assertNotIn("ledge.CanTouch = true", ledge, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))

if __name__ == "__main__":
    unittest.main()
