"""World pass 5 round 12: BETA Guidance accept must toast accepted and already-active starter quests like the map."""
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "Guidance.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "Guidance.luau"
class T(unittest.TestCase):
    def test_accept_toasts(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            a = s.index("function Guidance.accept(player: Player)")
            b = s.index("-- ---------------------------------------------------------------- the events", a)
            block = s[a:b]
            self.assertIn('player:SetAttribute("BETA_Toast", "Quest accepted: " .. step.title)', block, str(p))
            self.assertIn('player:SetAttribute("BETA_Toast", "Quest already active: " .. tostring(step.title))', block, str(p))
            self.assertIn('step.key == "first_seam" and not (s.awarded[1] == true)', block, str(p))
            self.assertIn("player:SetAttribute(\"BETA_ToastAt\", os.clock())", block, str(p))
if __name__ == "__main__": unittest.main()
