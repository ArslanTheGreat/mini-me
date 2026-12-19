"""World pass 10 round 4: FallSave.step requires a BasePart HumanoidRootPart before reading Position.

Fresh fault: step only tested that a child named HumanoidRootPart existed. A Folder or other
non-BasePart child reached root.Position every frame and errored the fall save; rescue would also
write AssemblyLinearVelocity and CFrame on it.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "FallSave.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "FallSave.luau"


class T(unittest.TestCase):
    def test_step_requires_basepart_root(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            step = s[s.index("local function step()"):s.index("-- Pass 94: the cause")]
            self.assertIn('if root and root:IsA("BasePart") and hum and hum.Health > 0 then', step, str(p))
            self.assertNotIn("if root and hum and hum.Health > 0 then", step, str(p))
        # map-only spots stay in the map copy
        self.assertIn("Hollow shaft landing", M.read_text(encoding="utf-8"))
        self.assertNotIn("Hollow shaft landing", B.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
