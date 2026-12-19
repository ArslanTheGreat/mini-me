"""World pass 11 round 6: HoleGrid.start normalizes a non-boolean walkOnly flag.

Fresh fault: any truthy value such as a string or table counted as walkOnly, so the grid skipped
filling and did not mark started, while any falsey non-nil value also acted like walkOnly.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "HoleGrid.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "HoleGrid.luau"


class T(unittest.TestCase):
    def test_walk_only_is_strict_boolean(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            body = s[s.index("function HoleGrid.start("):]
            guard = "if walkOnly ~= true then\n\t\twalkOnly = nil\n\tend"
            self.assertIn(guard, body, str(p))
            self.assertLess(body.index(guard), body.index('workspace:FindFirstChild("HG_HoleGrid")'), str(p))
            self.assertIn("if walkOnly then\n\t\treturn #holes, filled\n\tend", body, str(p))
            self.assertLess(body.index("if walkOnly then"), body.index("started = true"), str(p))
        self.assertIn("HG_Beta_PlaceInfo", M.read_text(encoding="utf-8"))
        self.assertNotIn("HG_Beta_PlaceInfo", B.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
