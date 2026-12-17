"""The simple sprint wind: a few thin side lines, quick fade and off when sprint stops.

Reads the Luau source only; no Studio and no playtest.
"""

from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "SprintWind.luau"
MOVES = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PlayerMoves.luau"


def config_number(config: str, name: str) -> float:
    found = re.search(rf"\b{name}\s*=\s*(-?[\d.]+)", config)
    if not found:
        raise AssertionError(f"{name} is not in SprintWind.CONFIG")
    return float(found.group(1))


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


def keypoints(block: str) -> list[tuple[float, float]]:
    return [(float(t), float(v)) for t, v in
            re.findall(r"NumberSequenceKeypoint\.new\(([\d.]+),\s*([\d.]+)\)", block)]


class SprintWindTest(unittest.TestCase):
    def setUp(self) -> None:
        self.text = SOURCE.read_text(encoding="utf-8")
        self.code = code_only(self.text)
        found = re.search(r"SprintWind\.CONFIG\s*=\s*\{(.*?)\n\}", self.text, re.DOTALL)
        if not found:
            raise AssertionError("SprintWind.CONFIG is not in the module")
        self.config = found.group(1)
        points = re.search(r"points\s*=\s*\{([^}]*)\}", self.config)
        self.points = re.findall(r'"(\w+)"', points.group(1)) if points else []
        emit = re.search(r"^\s*emit\s*=\s*\{([^}]*)\}", self.config, re.M)
        self.emit = {key: int(value) for key, value in
                     re.findall(r"(\w+)\s*=\s*(\d+)", emit.group(1))} if emit else {}

    def test_simple_side_line_spawn(self) -> None:
        self.assertEqual(8.0, config_number(self.config, "streaks"),
                         "the burst must be only a few lines, not 32")
        self.assertEqual(["Left", "Right", "Back"], self.points,
                         "only the two sides and a few behind; no front point")
        self.assertNotIn("Front", self.config, "the front point was extra")
        self.assertNotIn("rings =", self.config, "one chest row is enough, not three rings")
        self.assertEqual({"Left": 3, "Right": 3, "Back": 2}, self.emit)
        self.assertEqual(8, sum(self.emit.values()), "the point counts must add up to streaks")
        sides = self.emit["Left"] + self.emit["Right"]
        self.assertEqual(6, sides)
        self.assertGreater(sides, self.emit["Back"] * 2, "the sides must carry most of the lines")
        self.assertEqual(3.0, sum(1 for _ in self.emit), "three emit points")
        self.assertGreater(config_number(self.config, "side"), 1.0,
                           "side lines emit beside the torso, not inside it")
        self.assertGreater(config_number(self.config, "back"), 0.0)
        self.assertGreater(config_number(self.config, "height"), 0.0)
        self.assertIn("for _, point in ipairs(CONFIG.points) do", self.code)
        self.assertIn("local count = CONFIG.emit[point] or 0", self.code)
        self.assertIn("return Vector3.new(-CONFIG.side, CONFIG.height, 0)", self.code)
        self.assertIn("return Vector3.new(CONFIG.side, CONFIG.height, 0)", self.code)
        self.assertIn("return Vector3.new(0, CONFIG.height, CONFIG.back)", self.code)

    def test_thin_quick_lines(self) -> None:
        self.assertGreaterEqual(config_number(self.config, "speedMin"), 50.0,
                                "the lines must be quick")
        self.assertLessEqual(config_number(self.config, "speedMax"), 120.0)
        size = re.search(r"size\s*=\s*NumberSequence\.new\(\{(.*?)\}\)", self.config, re.S)
        self.assertIsNotNone(size, "size sequence missing")
        keys = keypoints(size.group(1))
        self.assertTrue(keys)
        self.assertLessEqual(max(value for _, value in keys), 0.20,
                             "1.10-1.45 stud sparkles are not thin air lines")
        self.assertIn("texture = \"rbxasset://textures/particles/sparkles_main.dds\"", self.config)
        self.assertEqual(-8.0, config_number(self.config, "squash"))
        self.assertEqual(0.0, config_number(self.config, "spread"))
        self.assertIn("emitter.Size = CONFIG.size", self.code)
        self.assertIn("emitter.Speed = NumberRange.new(CONFIG.speedMin, CONFIG.speedMax)", self.code)

    def test_quick_fade(self) -> None:
        self.assertLessEqual(config_number(self.config, "lifeMax"), 0.30,
                             "0.42-0.68 s life is too long for a quick burst")
        self.assertGreaterEqual(config_number(self.config, "lifeMin"), 0.08)
        fade = re.search(r"transparency\s*=\s*NumberSequence\.new\(\{(.*?)\}\)", self.config, re.S)
        self.assertIsNotNone(fade, "transparency sequence missing")
        keys = keypoints(fade.group(1))
        self.assertTrue(keys)
        self.assertEqual(1.0, keys[-1][0])
        self.assertEqual(1.0, keys[-1][1], "the lines must fade fully out")
        self.assertLessEqual(keys[0][1], 0.20)
        early = [value for t, value in keys if t <= 0.5]
        self.assertTrue(early and max(early) >= 0.50, "the fade must already be well under way")
        self.assertIn("emitter.Lifetime = NumberRange.new(CONFIG.lifeMin, CONFIG.lifeMax)", self.code)
        self.assertIn("emitter.Transparency = CONFIG.transparency", self.code)

    def test_no_glow_or_extra_effect_layers(self) -> None:
        self.assertEqual(0.0, config_number(self.config, "lightEmission"), "the glow must be gone")
        self.assertIn("emitter.LightEmission = CONFIG.lightEmission", self.code)
        for old in ("sideColour", "sideLightEmission", "sideTransparency", "sideSpeedMin",
                    "sideSpeedMax", "sideLifeMin", "sideLifeMax", "sidePoints", "pointStyle"):
            self.assertNotIn(old, self.code, f"old heavy wind field {old} is still in the module")
        for forbidden in ("Trail", "Beam", "Highlight", "PointLight", "SpotLight", "SurfaceLight",
                          "Fire", "Smoke", "Aura", "ScreenGui", "BillboardGui", "TextLabel",
                          "ImageLabel", "GuiObject", "BlurEffect", "ColorCorrectionEffect"):
            self.assertNotIn(forbidden, self.code, f"extra effect {forbidden} must not be built")

    def test_one_part_three_attachments_three_emitters_one_sound_no_gui(self) -> None:
        self.assertEqual(3, len(self.points))
        self.assertEqual(1, len(re.findall(r'Instance\.new\("Part"\)', self.code)))
        self.assertEqual(1, len(re.findall(r'Instance\.new\("Attachment"\)', self.code)))
        self.assertEqual(1, len(re.findall(r'Instance\.new\("ParticleEmitter"\)', self.code)))
        self.assertEqual(1, len(re.findall(r'Instance\.new\("Sound"\)', self.code)))
        self.assertIn('SetAttribute("Rings", 1)', self.code)
        self.assertIn('SetAttribute("PointsPerRing", #CONFIG.points)', self.code)
        self.assertIn('SetAttribute("Attachments", #emitters)', self.code)
        self.assertIn('SetAttribute("Emitters", #emitters)', self.code)
        self.assertIn('SetAttribute("BurstParticles", CONFIG.streaks)', self.code)
        self.assertIn('SetAttribute("Gui", 0)', self.code)

    def test_every_line_is_parallel_along_the_movement_direction(self) -> None:
        self.assertEqual(1, len(re.findall(r"emitter\.EmissionDirection = Enum\.NormalId\.Back",
                                          self.code)))
        self.assertIn("emitter.Orientation = Enum.ParticleOrientation.VelocityParallel", self.code)
        self.assertIn("emitter.SpreadAngle = Vector2.new(CONFIG.spread, CONFIG.spread)", self.code)
        self.assertIn("emitter.Acceleration = Vector3.zero", self.code)
        self.assertIn("emitter.Drag = 0", self.code)
        self.assertIn("local velocity = root.AssemblyLinearVelocity", self.code)
        self.assertIn("if flat.Magnitude > 0.5 then", self.code)
        self.assertIn("return flat.Unit", self.code)
        self.assertIn("local rp = root.Position; if rp.X ~= rp.X or rp.Y ~= rp.Y or rp.Z ~= rp.Z or math.abs(rp.X) == math.huge or math.abs(rp.Y) == math.huge or math.abs(rp.Z) == math.huge then return end", self.code)
        self.assertIn("local dir = movementDirection(root)", self.code)
        self.assertIn("host.CFrame = CFrame.lookAt(rp, rp + dir)", self.code)

    def test_the_host_is_invisible_anchored_and_parented_to_the_character(self) -> None:
        self.assertIn("host.Anchored = true", self.code)
        self.assertIn("host.Transparency = 1", self.code)
        self.assertIn("host.CanCollide = false", self.code)
        self.assertIn("host.CanQuery = false", self.code)
        self.assertIn("host.CanTouch = false", self.code)
        self.assertIn("host.CastShadow = false", self.code)
        self.assertIn("host.Parent = character", self.code)
        self.assertIn("host.CFrame = root.CFrame", self.code)

    def test_the_sound_is_one_shot_low_volume_swordslash(self) -> None:
        self.assertIn('soundId = "rbxasset://sounds/swordslash.wav"', self.config)
        self.assertGreater(config_number(self.config, "soundVolume"), 0.0)
        self.assertLessEqual(config_number(self.config, "soundVolume"), 0.25)
        self.assertIn("sound.Looped = false", self.code)
        self.assertEqual(1, len(re.findall(r"sound:Play\(\)", self.code)))
        self.assertIn("soundPlays += 1", self.code)

    def test_starts_on_the_burst_edge_and_is_off_when_sprint_stops(self) -> None:
        self.assertIn('player:GetAttribute("HG_SprintBurst")', self.code)
        self.assertIn('player:GetAttributeChangedSignal("HG_SprintBurst"):Connect(evaluate)', self.code)
        self.assertIn("if burst > CONFIG.burstFloor then", self.code)
        self.assertIn("elseif active then", self.code)
        self.assertIn("startBurst()", self.code)
        self.assertIn("stopBurst()", self.code)
        self.assertIn("emitter:Emit(count)", self.code)
        self.assertIn('emitter:GetAttribute("Count")', self.code)
        stop = self.code[self.code.index("local function stopBurst()"):self.code.index(
            "local function evaluate()")]
        self.assertIn("stopFollow()", stop)
        self.assertIn('host:SetAttribute("Active", false)', stop)
        self.assertIn("emitter.Enabled = false", stop)
        self.assertIn("emitter.Rate = 0", stop)
        self.assertIn("publish()", stop)
        moves = MOVES.read_text(encoding="utf-8")
        self.assertIn("local burst = if burstLeft > 0 then burstLeft / BURST_TIME else 0", moves)
        self.assertIn('player:SetAttribute("HG_SprintBurst", burst)', moves)

    def test_safe_on_respawn_death_and_leaving(self) -> None:
        self.assertIn("player.CharacterAdded:Connect(evaluate)", self.code)
        self.assertIn("humanoid.Died:Connect(function()", self.code)
        died = self.code[self.code.index("humanoid.Died:Connect(function()"):]
        died = died[:died.index("\tend)")]
        self.assertIn("clearHost()", died)
        self.assertIn("publish()", died)
        self.assertIn("player.CharacterRemoving:Connect(function(character)", self.code)
        leave = self.code[self.code.index("player.CharacterRemoving:Connect"):]
        branch = leave[leave.index("if owner == character then"):]
        self.assertIn("clearHost()", branch)
        self.assertIn("galeActive = false", branch)
        self.assertIn("publish()", branch)
        self.assertLess(branch.index("galeActive = false"), branch.index("publish()"))
        clear = self.code[self.code.index("local function clearHost()"):self.code.index(
            "local function buildHost")]
        self.assertIn("followConn:Disconnect()", clear)
        self.assertIn("followConn = nil", clear)
        self.assertIn("host:Destroy()", clear)

    def test_it_never_reads_or_writes_the_camera_or_speed_and_changes_no_walk_numbers(self) -> None:
        self.assertNotIn("CurrentCamera", self.code)
        self.assertNotIn("Camera", self.code)
        self.assertNotIn("FieldOfView", self.code)
        self.assertNotIn("WalkSpeed =", self.code)
        self.assertNotIn("BURST_", self.code)
        self.assertNotIn("Config", self.code)
        self.assertNotIn("rbxassetid://", self.code)
        self.assertNotIn("http://", self.code)
        self.assertNotIn("https://", self.code)


if __name__ == "__main__":
    unittest.main()
