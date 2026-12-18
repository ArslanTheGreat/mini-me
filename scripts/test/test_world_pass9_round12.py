"""World pass 9 round 12: SeamWalk normalizes a non-table seams argument in all three entry points."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "SeamWalk.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "SeamWalk.luau"


class T(unittest.TestCase):
    def test_each_entry_point_clears_non_table_seams(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            chunks = {
                "clearance": s[s.index("function SeamWalk.clearance("):s.index("-- The next point for a body")],
                "next": s[s.index("function SeamWalk.next("):s.index("-- The nearest clear point")],
                "pullOut": s[s.index("function SeamWalk.pullOut("):s.index("return SeamWalk")],
            }
            for name, body in chunks.items():
                guard = 'if type(seams) ~= "table" then\n\t\tseams = {}\n\tend'
                self.assertIn(guard, body, f"{p} {name}")
                uses = []
                if "ipairs(seams or {})" in body:
                    uses.append(body.index("ipairs(seams or {})"))
                if "= SeamWalk.clearance(" in body:
                    uses.append(body.index("= SeamWalk.clearance("))
                first_use = min(uses)
                self.assertLess(body.index(guard), first_use, f"{p} {name}")
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
