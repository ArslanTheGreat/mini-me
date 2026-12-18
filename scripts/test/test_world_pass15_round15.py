"""World pass 15 round 15: PhotoHelper holdCamera validates the camera target before lookAt.

Fresh fault: the RenderStepped handler accepted any truthy _G.HG_CAM and called CFrame.lookAt(t.pos, t.look), so a malformed camera target errored every frame."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / 'projects/hidden-gems-beta/src/client/PhotoHelper.luau'
M = ROOT / 'projects/hidden-gems/Client/PhotoHelper.luau'


class T(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index('local function holdCamera()'):s.index('local function shoot(')]
            self.assertIn('if type(t) ~= "table" or typeof(t.pos) ~= "Vector3" or typeof(t.look) ~= "Vector3" or not cam then', block, str(p))
            self.assertNotIn('if not t or not cam then', block, str(p))
            self.assertLess(block.index('typeof(t.pos) ~= "Vector3"'), block.index('CFrame.lookAt(t.pos, t.look)'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
