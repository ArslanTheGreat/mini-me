"""NPC pass 24 round 19: DeepWell.pulse bump guards the PulseFrom and PulseTo writes inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass24Round19(unittest.TestCase):
    def test_round19_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function DeepWell.pulse'):code.index('function DeepWell.cheer')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() part:SetAttribute("PulseFrom", from) part:SetAttribute("PulseTo", to) end)', flat, path)
                self.assertIn('part:SetAttribute("PulseFrom", from)', block, path)
                self.assertIn('part:SetAttribute("PulseTo", to)', block, path)


if __name__ == "__main__":
    unittest.main()
