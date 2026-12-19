"""NPC pass 52 round 16: TalkBox: Shared, HudLayout and CloseButton waits are bounded with a quiet return (TEST ONLY)."""
import unittest

from scripts.test import npc_pass52_helpers as H


class NpcPass52Round16(unittest.TestCase):
    def test_fix(self):
        for base, rel in ((H.BETA, "client/TalkBox.luau"), (H.MAP, "Client/TalkBox.luau")):
            s = H.text(base / rel)
            top = s[:s.index("local TalkBox = {}")]
            self.assertIn('ReplicatedStorage:WaitForChild("Shared", 10)', top)
            self.assertIn('Shared:WaitForChild("HudLayout", 5)', top)
            self.assertIn('Shared:WaitForChild("CloseButton", 5)', top)
            self.assertIn("if not HudLayout or not CloseButton then", top)
            self.assertIn("return {}", top)
            self.assertNotIn('local Shared = ReplicatedStorage:WaitForChild("Shared")', top)
        self.assertEqual(H.text(H.BETA / "client/TalkBox.luau"), H.text(H.MAP / "Client/TalkBox.luau"))


if __name__ == "__main__":
    unittest.main()
