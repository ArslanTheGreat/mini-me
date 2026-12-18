"""World pass 12 round 13: AreaLight Light.start resets the light counter.

Fresh fault: Light.start reset hosts but never reset lights, so after a failed or repeated start
the total lights printed and reported was the running sum instead of that pass's count.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "AreaLight.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "AreaLight.luau"


class T(unittest.TestCase):
    def test_start_resets_lights_and_hosts(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("function Light.start()"):s.index("local old = workspace:FindFirstChild(\"HG_AreaLight\")")]
            self.assertIn("lights = 0", block, str(p))
            self.assertIn("hosts = {}", block, str(p))
            self.assertLess(block.index("lights = 0"), block.index("hosts = {}"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
