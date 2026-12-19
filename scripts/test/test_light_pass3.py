"""Brightness pass 3 and the walk-around fixes (local Studio lane, 18 Dec 2026).

Source pins only: no Studio or Play read exists in this test. It pins:
  * the cave light no longer writes ClockTime (the sky no longer jumps to night with stars);
  * lightSeams recolours the crystal body, cracks and shards to the tier seam colour;
  * BlockyLook pants slot is blank (dark legs and shoes), shirt stays ROBLOX Jacket;
  * the west walkway rail has a trail gap, the mine mouth has a ground MINE sign, and the
    Great Tree climb has a stair from the street up to the landing step;
  * BETA and map copies carry the same pass 3 lines.
"""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class CaveClock(unittest.TestCase):
    def test_no_cave_clock_write_in_beta_or_map(self) -> None:
        for path in (BETA / "client" / "UndergroundLight.luau", MAP / "Client" / "UndergroundLight.luau"):
            with self.subTest(path=path.as_posix()):
                src = read(path)
                code = "\n".join(line for line in src.splitlines() if not line.strip().startswith("--"))
                self.assertNotIn("Lighting.ClockTime = if preset then preset.clock", code)
                self.assertNotIn("Lighting.ClockTime = activePreset.clock", code)
                self.assertNotIn("Lighting.ClockTime = preset.clock", code)
                # the surface hour still comes back from the server's own hour on leaving
                self.assertIn('local hour = workspace:GetAttribute("HG_Hour")', code)
                self.assertIn("Lighting.ClockTime = hour", code)

    def test_presets_still_carry_their_own_brightness(self) -> None:
        for path in (BETA / "shared" / "CaveLight.luau", MAP / "Shared" / "CaveLight.luau"):
            with self.subTest(path=path.as_posix()):
                src = read(path)
                self.assertIn('LightZone_Mine = {', src)
                self.assertIn("brightness = 0.28", src)
                self.assertIn("brightness = 0.42", src)


class DarkFlag(unittest.TestCase):
    def test_zone_light_sets_boolean_true_for_day_cycle(self) -> None:
        for path in (BETA / "server" / "ZoneLight.luau", MAP / "Server" / "ZoneLight.luau"):
            with self.subTest(path=path.as_posix()):
                src = read(path)
                code = "\n".join(line for line in src.splitlines() if not line.strip().startswith("--"))
                self.assertIn("workspace:SetAttribute(ZoneLight.DARK_ATTRIBUTE, true)", code)
                self.assertNotIn("workspace:SetAttribute(ZoneLight.DARK_ATTRIBUTE, here)", code)


def test_day_cycle_checks_boolean_true() -> None:
    for path in (BETA / "server" / "DayCycle.luau", MAP / "Server" / "DayCycle.luau"):
        assert 'if workspace:GetAttribute("HG_DarkZone") == true then' in read(path), path


class SeamCrystal(unittest.TestCase):
    def test_light_seams_recolours_the_crystal_body(self) -> None:
        for path in (BETA / "server" / "VillageCavern.luau", MAP / "Server" / "VillageCavern.luau"):
            with self.subTest(path=path.as_posix()):
                src = read(path)
                start = src.index("function Cavern.lightSeams")
                end = src.index("\nend", start)
                body = src[start:end]
                self.assertIn('d.Name == "Core"', body)
                self.assertIn('d.Name == "Crack glow"', body)
                self.assertIn('string.sub(d.Name, 1, 5) == "Shard"', body)
                self.assertIn("d.Color = tier.seamColor", body)
                self.assertIn("Color3.fromRGB(168, 178, 172)", src)


class BlockyLookPass3(unittest.TestCase):
    def test_both_copies_identical_shirt_only(self) -> None:
        beta = BETA / "shared" / "BlockyLook.luau"
        copy = MAP / "Shared" / "BlockyLook.luau"
        self.assertEqual(beta.read_bytes(), copy.read_bytes(), "BETA and map BlockyLook must be byte-identical")
        src = read(beta)
        self.assertRegex(src, r"shirtAssetId\s*=\s*607785314\b")
        self.assertRegex(src, r"pantsAssetId\s*=\s*0\b")
        self.assertNotRegex(src, r"pantsAssetId\s*=\s*382537569\b")


class WalkAroundFixes(unittest.TestCase):
    def test_walkway_west_rail_gap(self) -> None:
        for path in (BETA / "server" / "VillageCavern.luau", MAP / "Server" / "VillageCavern.luau"):
            with self.subTest(path=path.as_posix()):
                src = read(path)
                self.assertIn("local gap = 4", src)
                self.assertIn("local inGap = side == -1 and z > zc - 2 and z < zc + 2", src)

    def test_mine_mouth_ground_sign(self) -> None:
        for path in (BETA / "server" / "VillageCavern.luau", MAP / "Server" / "VillageCavern.luau"):
            with self.subTest(path=path.as_posix()):
                src = read(path)
                self.assertIn('part(mouth, "Mine sign"', src)
                self.assertIn('signText.Text = "MINE"', src)

    def test_tree_climb_stairs_from_the_street(self) -> None:
        for path in (BETA / "server" / "GreatTreeRoute.luau", MAP / "Server" / "GreatTreeRoute.luau"):
            with self.subTest(path=path.as_posix()):
                src = read(path)
                self.assertIn("stairZ(4104, 0, 800, baseY, zLine + 1.6, 3.2)", src)
                self.assertIn('part("Route landing step", CFrame.new(4104, baseY - 0.2, zLine)', src)


if __name__ == "__main__":
    unittest.main()
