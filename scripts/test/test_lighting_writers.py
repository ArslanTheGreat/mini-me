"""Pass 135: one clock. The surface light is DayCycle's, the workings are ZoneLight's, no client writes.

Source-level checks only: which files assign to a Lighting property, and that the dark presets are fixed.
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
    def test_no_client_file_writes_lighting(self) -> None:
        offenders = {}
        for path in sorted((SRC / "client").glob("*.luau")):
            found = writes_in(path)
            if found:
                offenders[path.name] = found
        self.assertEqual(offenders, {}, "a client write is per player: the mixed patches the owner saw")

    def test_only_two_server_files_write_lighting(self) -> None:
        writers = {}
        for path in sorted((SRC / "server").glob("*.luau")):
            found = writes_in(path)
            if found:
                writers[path.name] = found
        self.assertEqual(sorted(writers), ["DayCycle.luau", "ZoneLight.luau"], writers)

    def test_the_surface_clock_yields_to_a_dark_zone(self) -> None:
        src = DAY.read_text(encoding="utf-8")
        self.assertIn('if workspace:GetAttribute("HG_DarkZone") then', src)
        body = src[src.index("function DayCycle.apply"):]
        body = body[: body.index("local p = DayCycle.preset(hour)")]
        self.assertIn("return false", body, "the clock must not write while a dark zone holds the light")

    def test_every_dark_zone_has_a_fixed_preset(self) -> None:
        src = ZONE.read_text(encoding="utf-8")
        for zone in ("mine", "cavern", "hall", "trail", "deepwell", "vault"):
            self.assertIn(f"{zone} = ", src, zone)
        self.assertIn("clock = 19.0", src)
        # the clock is a constant in every preset, so the mine reads the same at every hour
        self.assertNotIn("clock = hour", src)
        self.assertIn('ZoneLight.DARK_ATTRIBUTE = "HG_DarkZone"', src)

    def test_the_vault_mood_is_not_written_at_boot(self) -> None:
        self.assertEqual(writes_in(VAULT), [], "the vault mood is a per-zone preset now")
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
