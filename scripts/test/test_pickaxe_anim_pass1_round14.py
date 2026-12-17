"""Pickaxe feel pass 1 round 14: camera-facing slash arc offset toward the camera with stage tilt (TEST ONLY)."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PickaxeJuiceClient.luau"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class Round14SlashGeometry(unittest.TestCase):
    def test_slash_faces_the_camera_and_tilts_by_stage(self) -> None:
        c = code(CLIENT)
        end = c.index("local function impactFrameFlash") if "local function impactFrameFlash" in c else c.index("local function shake")
        sl = c[c.index("local function slash"):end]
        self.assertIn("local camera = workspace.CurrentCamera", sl)
        self.assertIn("local look = if camera then camera.CFrame.LookVector else Vector3.new(0, 0, -1)", sl)
        self.assertIn("local root = character and character:FindFirstChild(\"HumanoidRootPart\")", sl)
        self.assertIn("look = if root then root.CFrame.LookVector else Vector3.new(0, 0, -1)", sl)
        self.assertIn("local center = at - look * 0.45 + Vector3.new(0, 0.2, 0)", sl)
        self.assertIn("character:GetAttribute(\"HG_ImpactStage\") or character:GetAttribute(\"HG_ComboStage\")", sl)
        self.assertIn("stage = math.clamp(math.floor(stage), 1, 3)", sl)
        self.assertIn("local tiltDeg = if stage == 2 then -25 elseif stage == 3 then 25 else 0", sl)
        self.assertIn("local basis = CFrame.lookAt(center, center + look) * CFrame.Angles(0, 0, math.rad(tiltDeg))", sl)
        self.assertIn("arc.CFrame = basis * CFrame.new(", sl)
        self.assertIn("arc.Transparency = 0.08", sl)


if __name__ == "__main__":
    unittest.main()
