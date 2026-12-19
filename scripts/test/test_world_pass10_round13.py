"""World pass 10 round 13: TravelDoors Doors.start is idempotent.

Fresh fault: a second Doors.start added another TeleportInitFailed listener, another PlayerAdded
arrival hook and another startPortalLoop, duplicating retry handling and arrival teleports.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "TravelDoors.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "TravelDoors.luau"


class T(unittest.TestCase):
    def test_start_runs_once(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn("local started = false", s, str(p))
            block = s[s.index("function Doors.start()"):s.index("local built = 0")]
            self.assertIn("if started then", block, str(p))
            self.assertIn("return workspace:FindFirstChild(Cfg.folder)", block, str(p))
            self.assertIn("started = true", block, str(p))
            self.assertLess(block.index("if started then"), block.index("local holder = workspace:FindFirstChild(Cfg.folder)"), str(p))
            self.assertLess(s.index("if started then"), s.index("TeleportInitFailed:Connect"), str(p))
        # map copy keeps its own-store branch
        self.assertIn("startPortalLoop(holder)", M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
