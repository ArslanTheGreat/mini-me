"""NPC pass 37 round 06: NpcTalk closed handler guards the previous speaker Parent read inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass37Round06(unittest.TestCase):
    def test_round06_guard(self) -> None:
        pairs = [
            (H.BETA / "server/NpcTalk.luau", H.MAP / "Server/NpcTalk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function NpcTalk.start'):code.index('NpcTalk.dressed = dressed')]
                flat = " ".join(block.split())
                self.assertIn('local okClosedPrev, closedPrevAlive = pcall(function() if previous and previous.who and previous.who.Parent then return true end return false end)', flat, path)
                self.assertIn('if okClosedPrev and closedPrevAlive then local closedBusy = false pcall(function() closedBusy = releaseHold(player, previous.who) end) if not closedBusy then local said = previous.who:FindFirstChild("HG_LastLine")', flat, path)
                self.assertIn('if previous and previous.who and previous.who.Parent then', block, path)
                self.assertIn('local said = previous.who:FindFirstChild("HG_LastLine")', block, path)


if __name__ == "__main__":
    unittest.main()
