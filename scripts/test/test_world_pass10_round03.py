"""World pass 10 round 3: ToolInput disconnects the old character's child connections on respawn.

Fresh fault: watchCharacter connected ChildAdded and ChildRemoved on every new character and never
disconnected the previous character's connections, so each respawn stacked listeners and old
character child events kept running sync and watchTool.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "ToolInput.luau"
M = ROOT / "projects" / "hidden-gems" / "Client" / "ToolInput.luau"


class T(unittest.TestCase):
    def test_previous_character_connections_are_disconnected(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            self.assertIn("local charConns = {}", s, str(p))
            self.assertIn("local function disconnectChar()", s, str(p))
            block = s[s.index("local function watchCharacter("):s.index("player:GetAttributeChangedSignal(\"LanternOn\")")]
            self.assertIn("disconnectChar()", block, str(p))
            self.assertLess(block.index("disconnectChar()"), block.index("char.ChildAdded:Connect"), str(p))
            self.assertIn("table.insert(charConns, char.ChildAdded:Connect", block, str(p))
            self.assertIn("table.insert(charConns, char.ChildRemoved:Connect", block, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
