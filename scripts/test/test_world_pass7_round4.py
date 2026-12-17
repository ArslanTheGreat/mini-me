"""World pass 7 round 4: FallSave must ignore non-finite root positions before they poison its net."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "FallSave.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "FallSave.luau"

class T(unittest.TestCase):
    def test_non_finite_root_is_skipped_and_cleared(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            helper = s[s.index("local function finitePosition("):]
            helper = helper[:helper.index("\nend") + 4]
            for part in ("v.X == v.X", "v.Y == v.Y", "v.Z == v.Z", "math.huge"):
                self.assertIn(part, helper, str(p))
            step = s[s.index("local function step()"):s.index("local function fixStraySpawns()")]
            self.assertIn("if not finitePosition(root.Position) then", step, str(p))
            self.assertIn("last[player] = nil", step, str(p))
            self.assertIn("prevPos[player] = nil", step, str(p))
            self.assertIn("continue", step[step.index("if not finitePosition(root.Position) then"):][:160], str(p))
            self.assertIn("local pos = root.Position\n\t\t\tlocal oldPos = prevPos[player]\n\t\t\tlocal jump = if oldPos then (pos - oldPos).Magnitude else 0\n\t\t\tprevPos[player] = pos", s, str(p))

if __name__ == "__main__":
    unittest.main()
