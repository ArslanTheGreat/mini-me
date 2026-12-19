"""The sprint burst wind: side-heavy rings, parallel travel, cheap budget, and no camera or GUI code.

Reads the Luau source only; no Studio and no playtest.
"""

from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "SprintWind.luau"
RING = re.compile(
    r'\{\s*name = "(\w+)",\s*height = (-?[\d.]+),\s*front = ([\d.]+),\s*back = ([\d.]+),\s*'
    r'side = ([\d.]+),\s*(?:frontEmit = "\w+",\s*)?emit = \{ Front = (\d+), Left = (\d+), Right = (\d+), Back = (\d+) \}\s*\}'
)
POINTS = ("Front", "Left", "Right", "Back")


def config_number(text: str, name: str) -> float:
    found = re.search(rf"\b{name}\s*=\s*(-?[\d.]+)", text)
    if not found:
        raise AssertionError(f"{name} is not in SprintWind.CONFIG")
    return float(found.group(1))


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class SprintWindTest(unittest.TestCase):
    def setUp(self) -> None:
        self.text = SOURCE.read_text(encoding="utf-8")
        self.code = code_only(self.text)
        found = re.search(r"SprintWind\.CONFIG\s*=\s*\{(.*?)\n\}", self.text, re.DOTALL)
        if not found:
            raise AssertionError("SprintWind.CONFIG is not in the module")
        self.config = found.group(1)
        self.rings = [
            {
                "name": m.group(1),
                "height": float(m.group(2)),
                "front": float(m.group(3)),
                "back": float(m.group(4)),
                "side": float(m.group(5)),
                "emit": {
                    "Front": int(m.group(6)),
                    "Left": int(m.group(7)),
                    "Right": int(m.group(8)),
                    "Back": int(m.group(9)),
                },
            }
            for m in RING.finditer(self.config)
        ]

    def test_three_rings_head_chest_waist_cover_front_sides_and_back(self) -> None:
        self.assertEqual([r["name"] for r in self.rings], ["Head", "Chest", "Waist"])
        self.assertGreater(self.rings[0]["height"], self.rings[1]["height"])
        self.assertGreater(self.rings[1]["height"], self.rings[2]["height"])
        for ring in self.rings:
            self.assertGreater(ring["front"], 0, f"{ring['name']} needs a front point")
            self.assertGreater(ring["back"], 0, f"{ring['name']} needs a back point")
            self.assertGreater(ring["side"], 0, f"{ring['name']} needs left and right points")
            self.assertLessEqual(ring["side"], 1.0, f"{ring['name']} emits too far from the body")
            self.assertLessEqual(ring["front"], 0.8, f"{ring['name']} emits too far from the body")
            self.assertLessEqual(ring["back"], 0.8, f"{ring['name']} emits too far from the body")
            for point in POINTS:
                self.assertGreater(ring["emit"][point], 0, f"{ring['name']}/{point} would be empty")
        for point in POINTS:
            self.assertIn(f'"{point}"', self.config)
        self.assertIn("for _, ring in ipairs(CONFIG.rings) do", self.code)
        self.assertIn("for _, point in ipairs(CONFIG.points) do", self.code)
        # Pass 46 round 16 sanitizes ring fields through ringNumber before the Vector3 returns.
        self.assertIn("local function ringNumber(value)", self.code)
        self.assertIn("local height = ringNumber(ring.height)", self.code)
        self.assertIn("local front = ringNumber(ring.front)", self.code)
        self.assertIn("local side = ringNumber(ring.side)", self.code)
        self.assertIn("local back = ringNumber(ring.back)", self.code)
        self.assertIn("return Vector3.new(0, height, -front)", self.code)
        self.assertIn("return Vector3.new(-side, height, 0)", self.code)
        self.assertIn("return Vector3.new(side, height, 0)", self.code)
        self.assertIn("return Vector3.new(0, height, back)", self.code)

    def test_thirty_two_streaks_side_heavy_at_the_brief_numbers(self) -> None:
        self.assertEqual(32.0, config_number(self.config, "streaks"))
        self.assertEqual(3, len(self.rings), "three rings")
        self.assertIn('points = { "Front", "Left", "Right", "Back" }', self.config)
        self.assertEqual(3, len(re.findall(r'emit = \{ Front = \d+, Left = \d+, Right = \d+, Back = \d+ \}', self.config)),
                         "each ring needs front, left, right and back points")
        totals = {point: sum(r["emit"][point] for r in self.rings) for point in POINTS}
        self.assertEqual(32, sum(totals.values()), "burst must stay at 32 streaks")
        self.assertEqual(13, totals["Left"])
        self.assertEqual(13, totals["Right"])
        self.assertEqual(3, totals["Front"])
        self.assertEqual(3, totals["Back"])
        sides = totals["Left"] + totals["Right"]
        self.assertGreaterEqual(sides, 24, "most streaks must come from the two side points")
        self.assertLessEqual(totals["Back"], 4, "only a few streaks may come from the back")
        self.assertGreater(sides, totals["Back"] * 8, "the sides must dominate the back")
        self.assertEqual([4, 4, 5], [r["emit"]["Left"] for r in self.rings])
        self.assertEqual([4, 4, 5], [r["emit"]["Right"] for r in self.rings])

    def test_sides_are_longer_and_a_bit_brighter_than_front_and_back(self) -> None:
        self.assertEqual(42.0, config_number(self.config, "speedMin"))
        self.assertEqual(58.0, config_number(self.config, "speedMax"))
        self.assertEqual(0.42, config_number(self.config, "lifeMin"))
        self.assertEqual(0.58, config_number(self.config, "lifeMax"))
        self.assertEqual(52.0, config_number(self.config, "sideSpeedMin"))
        self.assertEqual(68.0, config_number(self.config, "sideSpeedMax"))
        self.assertEqual(0.52, config_number(self.config, "sideLifeMin"))
        self.assertEqual(0.68, config_number(self.config, "sideLifeMax"))
        self.assertGreater(config_number(self.config, "sideSpeedMin"), config_number(self.config, "speedMin"))
        self.assertGreater(config_number(self.config, "sideSpeedMax"), config_number(self.config, "speedMax"))
        self.assertGreater(config_number(self.config, "sideLifeMin"), config_number(self.config, "lifeMin"))
        self.assertGreater(config_number(self.config, "sideLifeMax"), config_number(self.config, "lifeMax"))
        self.assertEqual(0.95, config_number(self.config, "lightEmission"))
        self.assertEqual(1.0, config_number(self.config, "sideLightEmission"))
        self.assertIn("Color3.fromRGB(238, 248, 255)", self.config)
        self.assertIn("#EEF8FF", self.text)
        self.assertIn("Color3.fromRGB(255, 255, 255)", self.config)
        self.assertIn("sideTransparency = NumberSequence.new({", self.config)
        self.assertIn("NumberSequenceKeypoint.new(0.00, 0.04)", self.config)
        self.assertIn("NumberSequenceKeypoint.new(0.00, 0.10)", self.config)
        self.assertIn("local style = pointStyle(point)", self.code)
        self.assertIn("local function pointStyle(point)", self.code)
        self.assertIn("CONFIG.sidePoints[point] == true", self.code)
        self.assertIn("emitter.Speed = style.speed", self.code)
        self.assertIn("emitter.Lifetime = style.life", self.code)
        self.assertIn("emitter.Color = ColorSequence.new(style.colour)", self.code)
        self.assertIn("emitter.LightEmission = style.lightEmission", self.code)
        self.assertIn("emitter.Transparency = style.transparency", self.code)
        self.assertEqual(26.0, config_number(self.config, "spread"))
        self.assertEqual(24.0, config_number(self.config, "backSpread"))
        self.assertEqual(20.0, config_number(self.config, "sideSweep"))
        self.assertEqual(25.0, config_number(self.config, "frontSweep"))
        self.assertIn("squash = -8", self.config)
        self.assertIn("local count = ring.emit[point] or 0", self.code)
        self.assertIn("emitter:SetAttribute(\"Count\", count)", self.code)
        self.assertIn("emitted += count", self.code)
        self.assertIn("lastBurst += count", self.code)
        self.assertIn('SetAttribute("HG_SprintWindLastBurst", lastBurst)', self.code)
        self.assertIn("emitter:Emit(count)", self.code)

    def test_one_part_twelve_attachments_twelve_emitters_one_sound_no_gui(self) -> None:
        self.assertEqual(3 * 4, len(self.rings) * 4)
        self.assertEqual(1, len(re.findall(r'Instance\.new\("Part"\)', self.code)))
        self.assertEqual(1, len(re.findall(r'Instance\.new\("Attachment"\)', self.code)))
        self.assertEqual(1, len(re.findall(r'Instance\.new\("ParticleEmitter"\)', self.code)))
        self.assertEqual(1, len(re.findall(r'Instance\.new\("Sound"\)', self.code)))
        for forbidden in ("ScreenGui", "BillboardGui", "TextLabel", "ImageLabel", "GuiObject"):
            self.assertNotIn(forbidden, self.code)
        self.assertIn('SetAttribute("Attachments", #emitters)', self.code)
        self.assertIn('SetAttribute("Emitters", #emitters)', self.code)
        self.assertIn('SetAttribute("BurstParticles", CONFIG.streaks)', self.code)
        self.assertIn('SetAttribute("Gui", 0)', self.code)

    def test_every_streak_is_parallel_along_the_movement_direction(self) -> None:
        self.assertIn("local function pointEmission(ring, point)", self.code)
        self.assertEqual(5, len(re.findall(r"return Enum\.NormalId\.(?:Left|Right|Back)", self.code)))
        self.assertIn('if ring.frontEmit == "Right" then', self.code)
        self.assertIn("emitter.Orientation = Enum.ParticleOrientation.VelocityParallel", self.code)
        self.assertIn("emitter.SpreadAngle = Vector2.new(spread, spread)", self.code)
        self.assertEqual(26.0, config_number(self.config, "spread"))
        self.assertEqual(24.0, config_number(self.config, "backSpread"))
        self.assertEqual(20.0, config_number(self.config, "sideSweep"))
        self.assertEqual(25.0, config_number(self.config, "frontSweep"))
        self.assertIn("emitter.Acceleration = Vector3.zero", self.code)
        self.assertIn("emitter.Drag = 0", self.code)
        self.assertIn("local velocity = root.AssemblyLinearVelocity", self.code)
        # Pass 26 round 9 (c65849e5): the flat magnitude is read once and guards non-finite and huge finite values.
        self.assertIn("local flatMag = flat.Magnitude", self.code)
        self.assertIn("if flatMag > 0.5 and flatMag < math.huge then", self.code)
        self.assertIn("return flat.Unit", self.code)
        self.assertIn("host.CFrame = CFrame.lookAt(pos, pos + dir)", self.code)

    def test_the_host_is_invisible_anchored_and_parented_to_the_character(self) -> None:
        self.assertIn("host.Anchored = true", self.code)
        self.assertIn("host.Transparency = 1", self.code)
        self.assertIn("host.CanCollide = false", self.code)
        self.assertIn("host.Parent = character", self.code)
        self.assertIn("host.CFrame = root.CFrame", self.code)
        self.assertIn("host.CFrame = CFrame.lookAt(pos, pos + dir)", self.code)

    def test_the_sound_is_one_shot_low_volume_swordslash(self) -> None:
        self.assertIn('soundId = "rbxasset://sounds/swordslash.wav"', self.config)
        self.assertLessEqual(config_number(self.config, "soundVolume"), 0.25)
        self.assertIn("sound.Looped = false", self.code)
        self.assertEqual(1, len(re.findall(r"sound:Play\(\)", self.code)))
        self.assertIn("soundPlays += 1", self.code)

    def test_no_new_textures_uploads_or_decals(self) -> None:
        self.assertIn('texture = "rbxasset://textures/particles/sparkles_main.dds"', self.config)
        self.assertIn("emitter.Texture = CONFIG.texture", self.code)
        self.assertNotIn("rbxassetid://", self.code)
        self.assertNotIn("Decal", self.code)
        self.assertNotIn("http://", self.code)
        self.assertNotIn("https://", self.code)

    def test_it_starts_on_the_burst_edge_and_stops_when_the_burst_ends(self) -> None:
        self.assertIn('player:GetAttribute("HG_SprintBurst")', self.code)
        self.assertIn("if not active then", self.code)
        self.assertIn("startBurst()", self.code)
        self.assertIn("stopBurst()", self.code)
        self.assertIn("emitter:Emit(count)", self.code)
        self.assertIn('emitter:GetAttribute("Count")', self.code)
        self.assertIn("emitter.Enabled = false", self.code)
        self.assertIn("emitter.Rate = 0", self.code)

    def test_it_never_reads_or_writes_the_camera(self) -> None:
        self.assertNotIn("CurrentCamera", self.code)
        self.assertNotIn("Camera", self.code.replace("CameraType", ""))
        self.assertNotIn("FieldOfView", self.code)

    def test_it_does_not_change_walk_sprint_or_burst_numbers(self) -> None:
        self.assertNotIn("WalkSpeed =", self.code)
        self.assertNotIn("BURST_", self.code)
        self.assertNotIn("Config", self.code)


if __name__ == "__main__":
    unittest.main()
