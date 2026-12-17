"""World pass 7 round 17: TreeDepthClient must reset its walk baseline when the character/root changes."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "TreeDepthClient.luau"
M = ROOT / "projects" / "hidden-gems" / "Client" / "TreeDepthClient.luau"

class T(unittest.TestCase):
    def test_last_pos_resets_on_new_root_and_missing_root(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn("local lastRoot = nil", s, str(p))
            tick = s[s.index("local function tick(dt)"):s.index("RunService.Heartbeat:Connect")]
            self.assertIn("if lastRoot ~= root then\n\t\tlastRoot = root\n\t\tlastPos = nil\n\tend", tick, str(p))
            self.assertIn("lastRoot = nil", tick[:tick.index("local camPos")], str(p))
            self.assertIn("lastPos = nil", tick[:tick.index("local camPos")], str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))

if __name__ == "__main__":
    unittest.main()
