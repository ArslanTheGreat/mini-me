"""World pass 6 round 15: BETA FallSave stuck rescue must check safe ground and clear st.n like the map."""
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "FallSave.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "FallSave.luau"
class T(unittest.TestCase):
    def test_stuck_safe_ground(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("if st.n >= 2 and rigDistance > 80 and root.Position.Y < 300 then"):s.index('player:SetAttribute("HG_SaveAt"', s.index("if st.n >= 2 and rigDistance > 80"))]
            self.assertIn("local previousSpot = rec.spot", block, str(p))
            self.assertIn("local safe = nearestSafeGround(root.Position, character)", block, str(p))
            self.assertIn('rec = { cf = safe, spot = "named ground (checked)" }', block, str(p))
            self.assertNotIn("for _, spot in ipairs(SPOTS)", block, str(p))
            tail = block.split("if safe then", 1)[1]
            self.assertIn("st.n = 0", tail, str(p))
if __name__ == "__main__": unittest.main()
