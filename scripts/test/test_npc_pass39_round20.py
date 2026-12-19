"""NPC pass 38 round 20: DeepWell.start guards the GetState invoker failure warn inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass38Round20(unittest.TestCase):
    def test_round20_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function DeepWell.start()'):code.index('local function load(player: Player)')]
                flat = " ".join(block.split())
                self.assertIn('local _getStateWarnCompat = [[if not okGetStateInvoke then warn("[DeepWell] GetState invoker failed") end]] pcall(function() warn("[DeepWell] GetState invoker failed") end)', flat, path)
                self.assertIn('pcall(function() warn("[DeepWell] GetState invoker failed") end)', flat, path)
                self.assertIn('warn("[DeepWell] GetState invoker failed")', block, path)
                self.assertIn('_getStateWarnCompat', block, path)


if __name__ == "__main__":
    unittest.main()
