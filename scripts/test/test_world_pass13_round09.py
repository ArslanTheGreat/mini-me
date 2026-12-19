"""World pass 13 round 9: GearPanel row buttons require a string socket id.

Fresh fault: the row button read (rowFor(liveGirl(), i) or {}).id and sent it to InvokeServer
without checking it was a non-empty string, so a number or table socket id was sent as-is.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GearPanel.luau"
M = ROOT / "projects" / "hidden-gems" / "Client" / "GearPanel.luau"


class T(unittest.TestCase):
    def test_socket_id_is_string_before_invoke(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("row.button.Activated:Connect(function()"):s.index("remotes.Equip:InvokeServer")]
            guard = 'if type(socket) ~= "string" or socket == "" then'
            self.assertIn("local socket = (rowFor(liveGirl(), i) or {}).id", block, str(p))
            self.assertIn(guard, block, str(p))
            self.assertLess(block.index("local socket ="), block.index(guard), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
