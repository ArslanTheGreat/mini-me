"""World pass 5 round 14: BETA Guidance sweep must read Seams.all with a BETA_Nodes fallback like the map."""
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "Guidance.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "Guidance.luau"
class T(unittest.TestCase):
    def test_sweep_all_seams(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            a = s.index("local function sweepCheck(player: Player)")
            b = s.index("local function payDaily(player: Player)", a)
            block = s[a:b]
            self.assertIn("local seen = {}", block, str(p))
            self.assertIn("local okSeams, SeamList = pcall(function()", block, str(p))
            self.assertIn('require(game:GetService("ReplicatedStorage"):WaitForChild("Shared"):WaitForChild("Seams"))', block, str(p))
            self.assertIn("if okAll and type(entries) == \"table\" then", block, str(p))
            # NPC pass 14 round 16 (44d9d566) guards a non-table entry before reading .model.
            self.assertIn('if type(entry) == "table" then', block, str(p))
            self.assertIn("item = entry.model or entry", block, str(p))
            self.assertIn("note(item)", block, str(p))
            self.assertIn("if not gotAll then", block, str(p))
            self.assertIn("if changed then\n\t\t\t\tstash(player, s, true)", block, str(p))
if __name__ == "__main__": unittest.main()
