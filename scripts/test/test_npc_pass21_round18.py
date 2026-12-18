"""NPC pass 21 round 18: DeepWell.pulse guards ring colour reads, writes and delayed restore"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass21Round18(unittest.TestCase):
    def test_pulse_ring_colour_pcall(self) -> None:
        for path in (H.BETA / "server" / "DeepWell.luau", H.MAP / "Server" / "DeepWell.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("for _, ring in ipairs(rings) do"):code.index('print("[DeepWell] portal pulses for the pull price")')]
            self.assertIn("local okRing, was = pcall(function()", block, path)
            self.assertIn("return ring.Color", block, path)
            self.assertIn('ring.Color = Color3.fromRGB(255, 236, 200)', block, path)
            self.assertIn("local okParent, alive = pcall(function()", block, path)
            self.assertIn("return ring.Parent", block, path)
            self.assertIn("ring.Color = was", block, path)
        self.assertEqual(H.text(H.BETA / "server" / "DeepWell.luau"), H.text(H.MAP / "Server" / "DeepWell.luau"))


if __name__ == "__main__":
    unittest.main()
