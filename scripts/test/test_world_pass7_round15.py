"""World pass 7 round 15: SeamFloor ground rays must ignore water so water is never a seam floor."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "SeamFloor.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "SeamFloor.luau"

class T(unittest.TestCase):
    def test_floor_params_ignore_water(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("local function floorParams(exclude): RaycastParams"):]
            block = block[:block.index("\nend") + 4]
            self.assertIn("params.RespectCanCollide = true", block, str(p))
            self.assertIn("params.IgnoreWater = true", block, str(p))
            self.assertIn("params.FilterType = Enum.RaycastFilterType.Exclude", block, str(p))
            self.assertIn("workspace:Raycast(Vector3.new(seamPos.X - 2, seamPos.Y + 2, seamPos.Z), Vector3.new(0, -30, 0), params)", s, str(p))

if __name__ == "__main__":
    unittest.main()
