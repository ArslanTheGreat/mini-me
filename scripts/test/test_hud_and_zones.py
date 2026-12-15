"""Gates for the HUD layout and the per-player mine light (pass 123).

The numbers come from the real code, not from a test dummy: `scripts/measure_hud.luau` runs the same
ReplicatedStorage/Shared/HudLayout module the game positions its bar with, and `scripts/check_zones.luau`
runs the same Zones module the client asks about its volume. Both run under the repo's Luau binary.
"""
from __future__ import annotations

import json
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LUAU = ROOT / ".tools" / "luau"
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client"
SERVER = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"
SHARED = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared"

SIZES = ("small phone", "phone", "tablet")


def run_luau(script: str) -> dict:
    out = subprocess.run(
        [str(LUAU), str(ROOT / "scripts" / script), "-a", "--json"],
        cwd=ROOT, capture_output=True, text=True, timeout=120,
    )
    assert out.returncode == 0, out.stderr or out.stdout
    return json.loads(out.stdout)


@unittest.skipUnless(LUAU.is_file(), "the Luau binary is not in .tools")
class HudLayoutMeasurementTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.data = run_luau("measure_hud.luau")
        cls.by_name = {row["name"]: row for row in cls.data["sizes"]}

    def test_three_screen_sizes_are_measured(self) -> None:
        self.assertEqual([row["name"] for row in self.data["sizes"]], list(SIZES))

    def test_every_button_keeps_the_44_px_short_side(self) -> None:
        for name in SIZES:
            row = self.by_name[name]
            self.assertGreaterEqual(row["minTouchPx"], 44, f"{name}: {row}")

    def test_no_two_visible_elements_overlap(self) -> None:
        for name in SIZES:
            row = self.by_name[name]
            self.assertEqual(row["overlaps"], 0, f"{name}: {row}")

    def test_the_middle_band_is_empty(self) -> None:
        for name in SIZES:
            row = self.by_name[name]
            self.assertGreaterEqual(row["middleEmpty"], 0.7, f"{name}: {row}")
            self.assertEqual(row["centreClear"], 1.0, f"{name}: the centre is not clear")

    def test_cards_keep_a_margin_and_a_gap(self) -> None:
        for name in SIZES:
            row = self.by_name[name]
            self.assertGreaterEqual(row["cardGap"], 8, f"{name}: cards touch")
            self.assertGreaterEqual(row["cardMargin"], 12, f"{name}: cards clip the edge")


class HudSourceTest(unittest.TestCase):
    def test_the_bottom_bar_is_one_row_from_the_shared_layout(self) -> None:
        text = (CLIENT / "VillageSnipeHud.luau").read_text(encoding="utf-8")
        self.assertIn("H.bind(gui", text)
        self.assertIn("H.place(row,p.bar.row)", text)
        self.assertNotIn("MobileStrip", text, "the second bottom row is back")
        self.assertNotIn("fromOffset(660, 68)", text, "the fixed 660 px row is back")
        self.assertNotIn("UDim2.fromOffset(96, 64)", text)

    def test_every_button_label_is_clamped(self) -> None:
        text = (CLIENT / "VillageSnipeHud.luau").read_text(encoding="utf-8")
        self.assertIn("UITextSizeConstraint", text)
        self.assertIn("HudLayout.displayName", text)

    def test_no_raw_instance_names_or_key_hints_on_screen(self) -> None:
        text = (CLIENT / "GirlCardsClient.luau").read_text(encoding="utf-8")
        self.assertNotIn('"PARTY  [Q]"', text)
        self.assertIn("HudLayout.displayName", text)
        hud = (CLIENT / "HudClient.luau").read_text(encoding="utf-8")
        self.assertIn("CoreGuiType.Backpack", hud,
                      "the default hotbar shows HG_Pickaxe and must stay off")
        self.assertNotIn('t.Text = "HG_', hud)

    def test_rarity_is_not_a_world_pill(self) -> None:
        text = (CLIENT / "VillageSnipeHud.luau").read_text(encoding="utf-8")
        self.assertNotIn("tag.Text = band.label", text)
        self.assertIn("H.tag(currentLayout,shown)", text)

    def test_the_banner_is_not_mid_screen(self) -> None:
        text = (CLIENT / "VillageSnipeHud.luau").read_text(encoding="utf-8")
        self.assertNotIn('spot.Position = UDim2.new(0.5, 0, 0, 74)', text)
        self.assertIn("spot.Position = UDim2.fromOffset(12, 70)", text)


@unittest.skipUnless(LUAU.is_file(), "the Luau binary is not in .tools")
class ZonesMeasurementTest(unittest.TestCase):
    def test_each_point_gets_its_own_volume(self) -> None:
        data = run_luau("check_zones.luau")
        self.assertEqual(data["failures"], 0, data["cases"])

    def test_the_server_never_darkens_the_whole_sky_by_height(self) -> None:
        text = (SERVER / "DayCycle.luau").read_text(encoding="utf-8")
        self.assertNotIn("anyoneUnderground", text, "the global Y test is back")
        self.assertNotIn("applyUnderground", text)
        self.assertIn("HG_DarkZone", text, "the clock must yield to a dark zone")

    def test_the_cave_light_is_the_players_own_and_the_server_holds_the_surface(self) -> None:
        """The owner's rule, 13 Dec: a cave is dark on the screen of the player inside it, and nowhere else."""
        text = (CLIENT / "UndergroundLight.luau").read_text(encoding="utf-8")
        cave = (SHARED / "CaveLight.luau").read_text(encoding="utf-8")
        self.assertIn("CaveLight.pick(position", text, "the client picks its own area")
        self.assertIn("TweenInfo.new(CaveLight.FADE", text, "0.4 s fade on this screen")
        self.assertIn('workspace:SetAttribute("HG_Zone"', text)
        self.assertIn("Lighting.ClockTime =", text, "the cave clock is set on this player's screen")
        code = "\n".join(line for line in text.splitlines() if not line.strip().startswith("--"))
        self.assertNotIn("HG_DarkZone", code, "the shared dark flag is the server's to set")
        self.assertIn("CaveLight.PRESETS", cave, "one fixed look per named area")
        zone = (SERVER / "ZoneLight.luau").read_text(encoding="utf-8")
        self.assertIn("HG_DarkZone", zone, "the server only reports who is underground")
        self.assertNotIn("Lighting.ClockTime =", zone, "the server writes no cave light")

    def test_zones_is_volume_based_not_a_height_test(self) -> None:
        text = (SHARED / "Zones.luau").read_text(encoding="utf-8")
        for needle in ("volumes", "function Zones.of", "function Zones.contains", "function Zones.isDark"):
            self.assertIn(needle, text)
        self.assertIn("min", text)
        self.assertIn("max", text)


if __name__ == "__main__":
    unittest.main()
