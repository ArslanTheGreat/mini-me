"""World pass 13 round 14: RusticLook.flickerStart is idempotent.

Fresh fault: flickerStart is public and had no guard, so a second call started a second
Heartbeat loop over the same lights.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "RusticLook.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "RusticLook.luau"


class T(unittest.TestCase):
    def test_flicker_start_runs_once(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("function Look.flickerStart()"):s.index("local function lanternAt(")]
            self.assertIn("local flickerStarted = false", s[:s.index("function Look.flickerStart()")], str(p))
            guard = "if flickerStarted then\n\t\treturn\n\tend"
            self.assertIn(guard, block, str(p))
            self.assertIn("flickerStarted = true", block, str(p))
            self.assertLess(block.index(guard), block.index("flickerStarted = true"), str(p))
            self.assertLess(block.index("flickerStarted = true"), block.index("RunService.Heartbeat:Connect"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
