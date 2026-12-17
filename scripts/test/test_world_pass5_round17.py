"""World pass 5 round 17: BETA FallSave must forget ground after a one-frame teleport like the map."""
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "FallSave.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "FallSave.luau"
class T(unittest.TestCase):
    def test_prev_pos_teleport_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn("local prevPos = {}", s, str(p))
            self.assertIn("local pos = root.Position\n\t\t\tlocal oldPos = prevPos[player]\n\t\t\tlocal jump = if oldPos then (pos - oldPos).Magnitude else 0\n\t\t\tprevPos[player] = pos", s, str(p))
            self.assertIn("local byJump = jump > 45", s, str(p))
            self.assertIn("byJump or (moved > 60 and root.Position.Y > rec.cf.Position.Y - DROP) then", s, str(p))
            self.assertGreaterEqual(s.count("prevPos[player] = nil"), 3, str(p))
if __name__ == "__main__": unittest.main()
