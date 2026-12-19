"""World pass 12 round 3: UltimateBar guards payload.seconds before tonumber.

Fresh fault: the HG_Ultimate handler called tonumber(payload.seconds) directly, so a table or
boolean seconds value errored the payload handler before Cinema.play could use the default.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "UltimateBar.luau"
M = ROOT / "projects" / "hidden-gems" / "Client" / "UltimateBar.luau"


class T(unittest.TestCase):
    def test_payload_seconds_has_type_guard_before_tonumber(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("remote.OnClientEvent:Connect"):s.index("task.spawn(function()")]
            decl = "local rawSeconds = payload.seconds"
            guard = 'if type(rawSeconds) ~= "number" and type(rawSeconds) ~= "string" then'
            use = "seconds = finiteNumber(tonumber(rawSeconds), Ultimate.CINEMATIC),"
            self.assertIn(decl, block, str(p))
            self.assertIn(guard, block, str(p))
            self.assertIn(use, block, str(p))
            self.assertNotIn("tonumber(payload.seconds)", block, str(p))
            self.assertLess(block.index(decl), block.index(guard), str(p))
            self.assertLess(block.index(guard), block.index(use), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
