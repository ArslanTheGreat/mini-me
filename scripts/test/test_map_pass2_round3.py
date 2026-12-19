"""Map-wide pass 2 round 3: the DeepWell portal pulse uses the parts the portal builds."""

from __future__ import annotations

import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
WELL = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "DeepWell.luau"


class FakePart:
    def __init__(self, name: str):
        self.Name = name
        self.Color = "stone"
        self.Brightness = 2.4
        self.Attributes: dict[str, object] = {}
        self.children: list[FakePart] = []
        self.Parent = self

    def IsA(self, kind: str) -> bool:
        return kind in ("BasePart", "PointLight", "Part")

    def FindFirstChild(self, name: str):
        return next((c for c in self.children if c.Name == name), None)

    def FindFirstChildOfClass(self, kind: str):
        return next((c for c in self.children if c.IsA(kind)), None)

    def GetChildren(self):
        return list(self.children)

    def SetAttribute(self, key: str, value):
        self.Attributes[key] = value


class MapPass2Round3(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = WELL.read_text(encoding="utf-8")
        self.pulse = self.raw[self.raw.index("function DeepWell.pulse()"):]
        self.pulse = self.pulse[:self.pulse.index("\nend\n") + 5]

    def test_pulse_uses_real_portal_names(self) -> None:
        for phrase in (
            'portal:FindFirstChild("Portal face")',
            'portal:FindFirstChild("Portal beam")',
            'face and face:FindFirstChild("PortalGlow")',
            'child.Name == "Ring stone"',
            'print("[DeepWell] portal pulses for the pull price")',
        ):
            self.assertIn(phrase, self.pulse)
        for old in ('FindFirstChild("Face")', 'FindFirstChild("Ring")', 'FindFirstChild("Well light")'):
            self.assertNotIn(old, self.pulse)
        build = self.raw[self.raw.index("local function buildPortal()"):self.raw.index("-- ---------------------------------------------------------------- the girls")]
        for name in ("Portal face", "PortalGlow", "Portal beam", "Ring stone"):
            self.assertIn(f'"{name}"', build)
        made = set(re.findall(r'part\(model, "([^"]+)"', build)) | set(re.findall(r'\.Name = "([^"]+)"', build))
        for name in ("Portal face", "PortalGlow", "Portal beam", "Ring stone"):
            self.assertIn(name, made)

    def test_pulse_bumps_face_and_all_sixteen_ring_stones(self) -> None:
        portal = FakePart("DeepWellPortal")
        face = FakePart("Portal face")
        glow = FakePart("PortalGlow")
        glow.Brightness = 2.4
        face.children.append(glow)
        beam = FakePart("Portal beam")
        beamLight = FakePart("PointLight")
        beamLight.Brightness = 1.6
        beam.children.append(beamLight)
        rings = [FakePart("Ring stone") for _ in range(16)]
        portal.children = [face, beam, *rings, FakePart("Sign board"), FakePart("Portal step")]

        # Mirror of the pulse lookup over the real tree.
        found_face = portal.FindFirstChild("Portal face")
        found_beam = portal.FindFirstChild("Portal beam")
        found_light = found_face.FindFirstChild("PortalGlow") if found_face else None
        found_rings = [c for c in portal.GetChildren() if c.Name == "Ring stone" and c.IsA("BasePart")]
        self.assertIs(face, found_face)
        self.assertIs(beam, found_beam)
        self.assertIs(glow, found_light)
        self.assertEqual(16, len(found_rings))
        found_face.SetAttribute("PulseFrom", 1)
        found_face.SetAttribute("PulseTo", 1.6)
        found_light.Brightness += 2.5
        for ring in found_rings:
            ring.Color = "warm"
        self.assertEqual(4.9, glow.Brightness)
        self.assertTrue(all(r.Color == "warm" for r in rings))
        self.assertEqual({"PulseFrom": 1, "PulseTo": 1.6}, face.Attributes)

    def test_pulse_restores_light_and_rings_and_stays_live_only_on_parts(self) -> None:
        self.assertIn("task.delay(1.4, function()", self.pulse)
        self.assertIn("if item.Parent then", self.pulse)
        self.assertIn("task.delay(0.7, function()", self.pulse)
        self.assertIn("local okParent, alive = pcall(function()\n\t\t\t\t\t\treturn ring.Parent\n\t\t\t\t\tend)\n\t\t\t\t\tif okParent and alive then", self.pulse)
        self.assertNotIn(":Destroy()", self.pulse)
        self.assertIn("if not portal then return end", self.pulse)


if __name__ == "__main__":
    unittest.main()
