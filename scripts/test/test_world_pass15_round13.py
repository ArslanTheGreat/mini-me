"""World pass 15 round 13: AreaLight.Light.check skips a non-finite host position.

Fresh fault: Light.check raycast from d.Position raw and computed distance from it, so a host entry with a NaN or infinite Position poisoned the rig check instead of turning the light off."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / 'projects/hidden-gems-beta/src/server/AreaLight.luau'
M = ROOT / 'projects/hidden-gems/Server/AreaLight.luau'


class T(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index('function Light.check()'):]
            self.assertIn('local hostPos = d.Position', block, str(p))
            self.assertIn('if typeof(hostPos) ~= "Vector3" or hostPos.X ~= hostPos.X', block, str(p))
            self.assertIn('l.Enabled = false\n\t\t\t\tcontinue', block, str(p))
            self.assertLess(block.index('local hostPos = d.Position'), block.index('workspace:Raycast(d.Position, Vector3.new(0, -120, 0), params)'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
