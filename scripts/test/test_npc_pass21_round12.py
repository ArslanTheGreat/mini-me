"""NPC pass 21 round 12: People heartbeat reads anchor inside pcall and uses it for the waypoint gap"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass21Round12(unittest.TestCase):
    def test_heartbeat_anchor_and_gap(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            beat = code[code.index("RunService.Heartbeat:Connect"):]
            self.assertIn('if root and root:IsA("BasePart") and root.Parent then', beat, path)
            self.assertIn("local okPos, pos = pcall(function()", beat, path)
            self.assertIn("return root.Position", beat, path)
            self.assertIn("if okPos and pos and finite(pos.X) and finite(pos.Y) and finite(pos.Z) then", beat, path)
            self.assertIn("local gap = (anchor - target).Magnitude", beat, path)
            self.assertIn("local dir = target - anchor", beat, path)
            self.assertNotIn("local gap = (root.Position - target).Magnitude", beat, path)
            self.assertNotIn("local dir = target - root.Position", beat, path)
            self.assertNotIn("entry.humanoid:MoveTo(entry.root.Position + flatUnit * 3)", beat, path)
            self.assertNotIn("local here = entry.root.Position", beat, path)
        self.assertEqual(H.text(H.BETA / "server" / "People.luau"), H.text(H.MAP / "Server" / "People.luau"))


if __name__ == "__main__":
    unittest.main()
