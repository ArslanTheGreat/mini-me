"""World pass 5 round 10: BETA surface seams must sit above the floor with a base rock and FloorY like the map."""
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "VillageCavern.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "VillageCavern.luau"
class T(unittest.TestCase):
    def test_surface_seam_base_rock(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn("local seamModel = seam(holder, def, 200 + i, CFrame.new(ground + Vector3.new(0, 3.4, 0)))", s, str(p))
            self.assertIn('seamModel:SetAttribute("FloorY", ground.Y)', s, str(p))
            self.assertIn('part(seamModel, "Base rock", Vector3.new(5.4, 2, 5.4), CFrame.new(ground.X, ground.Y + 1, ground.Z), def.rock, def.rockMaterial, { CanCollide = false, CanQuery = false, CanTouch = false })', s, str(p))
if __name__ == "__main__": unittest.main()
