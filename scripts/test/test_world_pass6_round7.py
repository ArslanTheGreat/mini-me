"""World pass 6 round 7: BETA VillageCavern must keep seam Cut faces matte Slate with FaceTint like the map."""
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "VillageCavern.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "VillageCavern.luau"
class T(unittest.TestCase):
    def test_seam_matte_loop(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn('if d:IsA("BasePart") and d.Name == "Cut face" and d.Parent and d.Parent:GetAttribute("Cavern") then', s, str(p))
            self.assertIn("d.Material = Enum.Material.Slate", s, str(p))
            self.assertIn('local tint = d.Parent:GetAttribute("FaceTint")', s, str(p))
            self.assertIn("if typeof(tint) == \"Color3\" then", s, str(p))
if __name__ == "__main__": unittest.main()
