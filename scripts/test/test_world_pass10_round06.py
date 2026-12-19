"""World pass 10 round 6: AreaLight Light.check checks every rig host including street pools.

Fresh fault: point() parented the street pool lights onto the existing Lantern parts, not into
HG_AreaLight, and Light.check walked folder:GetChildren(). Those pools were never floor-checked,
so a floating street lantern pool passed the rig check.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "AreaLight.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "AreaLight.luau"


class T(unittest.TestCase):
    def test_check_walks_all_rig_hosts(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn("local hosts = {}", s, str(p))
            self.assertIn('table.insert(hosts, p)', s, str(p))
            self.assertIn('table.insert(hosts, host)', s, str(p))
            check = s[s.index("function Light.check()"):s.index("return Light")]
            self.assertIn("for _, d in ipairs(hosts) do", check, str(p))
            self.assertNotIn("for _, d in ipairs(folder:GetChildren()) do", check, str(p))
            start = s[s.index("function Light.start()"):s.index("function Light.check()")]
            self.assertIn("hosts = {}", start, str(p))
            self.assertLess(start.index("hosts = {}"), start.index("for _, d in ipairs(workspace:GetDescendants()) do"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
