"""Pass 139: the cave a player is in is dark for that player only.

The rule the owner set, and what this file holds:
  * three named areas: LightZone_Mine, LightZone_Vault, LightZone_DeepHall;
  * the smallest area wins, and no area is a height;
  * 0.4 s fade;
  * the surface clock is still DayCycle's, and it holds while a player is underground;
  * exactly ONE client file may write Lighting - the cave light - because a client write stays on
    that client. Any second client writer, or any server writer beyond DayCycle, is a bug.
"""

from __future__ import annotations

import re
import unittest
from pathlib import Path

BETA = Path(__file__).resolve().parents[2] / "projects" / "hidden-gems-beta"
SRC = BETA / "src"
DAY = SRC / "server" / "DayCycle.luau"
ZONE = SRC / "server" / "ZoneLight.luau"
VAULT = SRC / "server" / "VaultDress.luau"
CAVERN = SRC / "server" / "VillageCavern.luau"
CAVE = SRC / "shared" / "CaveLight.luau"
CAVE_CLIENT = SRC / "client" / "UndergroundLight.luau"
RESUME = BETA / "RESUME.md"

LIGHT_PROPS = (
    "ClockTime",
    "Brightness",
    "Ambient",
    "OutdoorAmbient",
    "FogColor",
    "FogStart",
    "FogEnd",
    "ExposureCompensation",
    "ColorShift_Top",
    "ColorShift_Bottom",
    "GlobalShadows",
    "ShadowSoftness",
    "EnvironmentDiffuseScale",
    "EnvironmentSpecularScale",
)

WRITE = re.compile(r"\bLighting\.(%s)\s*=" % "|".join(LIGHT_PROPS))


def writes_in(path: Path) -> list[str]:
    return [m.group(1) for m in WRITE.finditer(path.read_text(encoding="utf-8"))]


class LightingWritersTest(unittest.TestCase):
    def test_only_the_cave_light_writes_lighting_on_a_client(self) -> None:
        writers = {}
        for path in sorted((SRC / "client").glob("*.luau")):
            found = writes_in(path)
            if found:
                writers[path.name] = found
        self.assertEqual(sorted(writers), ["UndergroundLight.luau"], writers)

    def test_the_one_client_writer_is_the_cave_light_and_is_local(self) -> None:
        src = CAVE_CLIENT.read_text(encoding="utf-8")
        self.assertIn('require(Shared:WaitForChild("CaveLight"))', src)
        self.assertIn("Players.LocalPlayer", src)
        self.assertIn("TweenInfo.new(CaveLight.FADE", src)
        # a write on a client is that client's screen only; say so where the next reader looks
        self.assertIn("stays on that client", src)

    def test_only_daycycle_writes_lighting_on_the_server(self) -> None:
        writers = {}
        for path in sorted((SRC / "server").glob("*.luau")):
            found = writes_in(path)
            if found:
                writers[path.name] = found
        self.assertEqual(sorted(writers), ["DayCycle.luau"], writers)
        self.assertIn("no Lighting writes", ZONE.read_text(encoding="utf-8"))

    def test_the_surface_clock_yields_to_a_player_underground(self) -> None:
        src = DAY.read_text(encoding="utf-8")
        # World pass 12 round 6 (34dbf0ae) requires boolean true for HG_DarkZone.
        self.assertIn('if workspace:GetAttribute("HG_DarkZone") == true then', src)
        body = src[src.index("function DayCycle.apply"):]
        body = body[: body.index("local p = DayCycle.preset(hour)")]
        self.assertIn("return false", body, "the clock must not write while a cave player holds the light")

    def test_the_three_named_areas_and_the_fade(self) -> None:
        src = CAVE.read_text(encoding="utf-8")
        for name in ("LightZone_Mine", "LightZone_Vault", "LightZone_DeepHall"):
            self.assertIn(f'"{name}"', src, name)
            self.assertIn(f"{name} = {{", src, name)
        self.assertIn("CaveLight.FADE = 0.4", src)
        # smallest area wins, and it is a volume, not a height test
        self.assertIn("CaveLight.volume", src)
        self.assertIn("if v < bestVolume then", src)
        # a comparison against a bare number is a height rule; a comparison against a measured box edge is not
        self.assertIsNone(re.search(r"\.Y\s*<\s*-?\d", src), "an area is a box, never a height")
        self.assertNotIn("MOUTH_Y", src)
        self.assertNotIn("CAVERN_Y", src)

    def test_every_area_has_a_fixed_clock(self) -> None:
        src = CAVE.read_text(encoding="utf-8")
        self.assertNotIn("clock = hour", src)
        self.assertEqual(src.count("clock = "), 3)

    def test_the_server_reports_who_is_where(self) -> None:
        src = ZONE.read_text(encoding="utf-8")
        self.assertIn('ZoneLight.AREA_ATTRIBUTE = "HG_CaveArea"', src)
        self.assertIn('ZoneLight.DARK_ATTRIBUTE = "HG_DarkZone"', src)
        self.assertIn("CaveLight.pick(position, areas)", src)

    def test_the_vault_mood_is_not_written_at_boot(self) -> None:
        self.assertEqual(writes_in(VAULT), [], "the vault mood is an area preset now")
        self.assertIn("ZoneLight's vault preset", VAULT.read_text(encoding="utf-8"))

    def test_the_palette_pass_keeps_only_its_post_effects(self) -> None:
        src = CAVERN.read_text(encoding="utf-8")
        palette = src[src.index("local function applyPalette()"):]
        palette = palette[: palette.index("\nend\n")]
        self.assertNotIn("Lighting.ClockTime", palette)
        self.assertNotIn("Lighting.Brightness", palette)
        self.assertNotIn("Lighting.Ambient", palette)
        self.assertIn("GemGradePost", palette)

    def test_the_resume_line_tells_the_truth(self) -> None:
        text = RESUME.read_text(encoding="utf-8")
        self.assertIn("ZoneLight", text)
        self.assertNotIn("it no longer writes Lighting (that was the fight)", text)


if __name__ == "__main__":
    unittest.main()
