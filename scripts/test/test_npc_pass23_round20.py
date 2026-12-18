"""NPC pass 23 round 20: DeepWell.pulse guards the portal and face lookups inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass23Round20(unittest.TestCase):
    def test_pulse_portal_lookups_pcall(self) -> None:
        for path in (H.BETA / "server" / "DeepWell.luau", H.MAP / "Server" / "DeepWell.luau"):
            code = H.code_only(H.text(path))
            pulse = code[code.index("function DeepWell.pulse"):code.index("function DeepWell.cheer")]
            flat = " ".join(pulse.split())
            self.assertIn('local okPortal, portal = pcall(function() local portal = workspace:FindFirstChild("DeepWellPortal") return portal end)', flat, path)
            self.assertIn("if not okPortal then portal = nil end", flat, path)
            self.assertIn('local okFace, face = pcall(function() local face = portal:FindFirstChild("Portal face") return face end)', flat, path)
            self.assertIn('local okBeam, beam = pcall(function() local beam = portal:FindFirstChild("Portal beam") return beam end)', flat, path)
            self.assertIn('local okLight, _light = pcall(function() local _light = face and face:FindFirstChild("PortalGlow") return _light end)', flat, path)
            self.assertIn('local portal = workspace:FindFirstChild("DeepWellPortal")', pulse, path)
        self.assertEqual(H.text(H.BETA / "server" / "DeepWell.luau"), H.text(H.MAP / "Server" / "DeepWell.luau"))


if __name__ == "__main__":
    unittest.main()
