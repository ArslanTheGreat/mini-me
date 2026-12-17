"""World pass 7 round 5: HoleGrid walkOnly must not leave started=true and block a later real fill."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "HoleGrid.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "HoleGrid.luau"

class T(unittest.TestCase):
    def test_walk_only_returns_before_started(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            body = s[s.index("function HoleGrid.start("):]
            early = body.index("if walkOnly then")
            self.assertIn("return #holes, filled", body[early:early + 120], str(p))
            self.assertLess(early, body.index("started = true"), str(p))
            self.assertIn("started = true", body, str(p))
        self.assertIn("HG_Beta_PlaceInfo", M.read_text(encoding="utf-8"))
        self.assertNotIn("HG_Beta_PlaceInfo", B.read_text(encoding="utf-8"))

if __name__ == "__main__":
    unittest.main()
