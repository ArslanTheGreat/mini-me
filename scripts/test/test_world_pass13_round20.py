"""World pass 13 round 20: AreaLight.Light.check skips missing or non-instance light hosts.

Fresh fault: Light.check called d:FindFirstChildWhichIsA on every hosts entry, so a destroyed or
malformed host entry errored the public rig check.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "AreaLight.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "AreaLight.luau"


class T(unittest.TestCase):
    def test_check_guards_host_instance(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("function Light.check()"):s.index("return Light")]
            guard = 'if typeof(d) ~= "Instance" or not d.Parent then\n\t\t\tcontinue\n\t\tend'
            self.assertIn(guard, block, str(p))
            self.assertLess(block.index(guard), block.index('d:FindFirstChildWhichIsA("PointLight")'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
