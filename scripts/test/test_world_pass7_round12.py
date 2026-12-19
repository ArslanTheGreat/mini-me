"""World pass 7 round 12: TravelDoors groundAt must ignore water and respect collision like the map Top copy."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "TravelDoors.luau"
MS = ROOT / "projects" / "hidden-gems" / "Server" / "TravelDoors.luau"
MT = ROOT / "projects" / "hidden-gems" / "Server" / "Top" / "HG_TravelDoors.luau"

class T(unittest.TestCase):
    def test_ground_ray_flags_present(self):
        for p in (B, MS, MT):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("local function groundAt("):s.index("\nend", s.index("local function groundAt(")) + 4]
            self.assertIn("ray.FilterType = Enum.RaycastFilterType.Exclude", block, str(p))
            self.assertIn("ray.RespectCanCollide = true", block, str(p))
            self.assertIn("ray.IgnoreWater = true", block, str(p))
            # The Beta/map Server copy sanitises fallback before the ray; the map Top copy keeps its own older body.
            ray = "safeFallback + 40" if p != MT else "fallback + 40"
            if p != MT:
                self.assertIn("local safeFallback = if type(fallback) == \"number\"", block, str(p))
            self.assertIn(f"workspace:Raycast(Vector3.new(x, {ray}, z), Vector3.new(0, -80, 0), ray)", block, str(p))

if __name__ == "__main__":
    unittest.main()
