"""World pass 10 round 16: FloorPatch hasGround excludes its own patch folder from the ground ray.

Fresh fault: the overlap check excluded the patch folder but the raycast reused shared rayParams
with no instances, so a patch slab laid earlier in the same pass counted as ground and stopped
neighbouring patches.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "FloorPatch.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "FloorPatch.luau"


class T(unittest.TestCase):
    def test_ground_ray_excludes_patch_folder(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            fn = s[s.index("local function hasGround("):s.index("local function patch(")]
            self.assertIn("rayParams.FilterDescendantsInstances = { ignore }", fn, str(p))
            self.assertLess(fn.index("rayParams.FilterDescendantsInstances = { ignore }"), fn.index("workspace:Raycast("), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
