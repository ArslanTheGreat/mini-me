"""Pass 113 checks: the slow day/night cycle, and the underground look that must not follow it.

No game is needed. Every number is read from the source, so this runs in any checkout.
"""
from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta"
DAY = BETA / "src" / "server" / "DayCycle.luau"
LOOK = BETA / "src" / "server" / "RusticLook.luau"
AREA = BETA / "src" / "server" / "AreaLight.luau"
UNDER = BETA / "src" / "client" / "UndergroundLight.luau"
ZONE = BETA / "src" / "server" / "ZoneLight.luau"


def text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def code_only(source: str) -> str:
    return "\n".join(line for line in source.splitlines() if not line.strip().startswith("--"))


def keys(source: str) -> list[dict]:
    """Every keyframe row in KEYS, as numbers."""
    rows = []
    for line in source.splitlines():
        if "h =" not in line or "b =" not in line:
            continue
        row = {"h": float(re.search(r"h = ([0-9.]+)", line).group(1)),
               "b": float(re.search(r"\bb = ([0-9.]+)", line).group(1)),
               "exp": float(re.search(r"exp = ([0-9.]+)", line).group(1)),
               "amb": [int(x) for x in re.search(r"amb = \{ (\d+), (\d+), (\d+) \}", line).groups()],
               "out": [int(x) for x in re.search(r"out = \{ (\d+), (\d+), (\d+) \}", line).groups()],
               "top": [int(x) for x in re.search(r"top = \{ (\d+), (\d+), (\d+) \}", line).groups()],
               "den": float(re.search(r"den = ([0-9.]+)", line).group(1))}
        rows.append(row)
    return rows


class CycleLength(unittest.TestCase):
    def setUp(self) -> None:
        self.src = text(DAY)
        self.rows = keys(self.src)

    def test_a_full_day_is_between_thirty_and_sixty_real_minutes(self) -> None:
        minutes = float(re.search(r"DayCycle\.CYCLE_MINUTES = (\d+)", self.src).group(1))
        self.assertGreaterEqual(minutes, 30, "a shorter day would snap while a player watches")
        self.assertLessEqual(minutes, 60, "a longer day would never finish in one session")
        self.assertEqual(minutes, 45, "the chosen length is 45 minutes, and the comments say why")

    def test_the_reason_for_forty_five_minutes_is_in_the_file(self) -> None:
        self.assertIn("45 real minutes", self.src)
        self.assertIn("28 minutes of real time", self.src, "daylight length must be written down")
        self.assertIn("17 minutes", self.src, "night length must be written down")

    def test_keyframes_cover_the_whole_day_with_no_gaps(self) -> None:
        hours = [r["h"] for r in self.rows]
        self.assertEqual(hours, sorted(hours), "key hours must run forward")
        self.assertEqual(hours[0], 0.0)
        self.assertEqual(hours[-1], 24.0)
        for a, b in zip(hours, hours[1:]):
            self.assertLess(b - a, 5.0, f"a gap from {a} to {b} would show as a step")

    def test_the_clock_starts_in_the_morning_not_at_dusk(self) -> None:
        self.assertIn("8.0", self.src)
        self.assertNotIn("Lighting.ClockTime = 18.1", code_only(self.src), "a fixed dusk must not remain here")


class Smoothing(unittest.TestCase):
    def setUp(self) -> None:
        self.src = text(DAY)

    def test_every_channel_is_lerped_between_two_keys(self) -> None:
        for channel in ("brightness", "ambient", "outdoorAmbient", "colourShiftTop", "colourShiftBottom", "exposure"):
            self.assertIn(channel, self.src, f"{channel} must be driven by the cycle")

    def test_sun_and_moon_come_from_the_clock(self) -> None:
        self.assertIn("Lighting.ClockTime = p.hour", self.src, "the sun and moon must move with the hour")
        self.assertIn("GeographicLatitude", self.src, "a low arc keeps the light warm")

    def test_noon_is_not_washed_out(self) -> None:
        noon = [r for r in keys(self.src) if r["h"] == 12.0][0]
        self.assertLessEqual(noon["b"], 2.8, "too much brightness at noon flattens the rustic palette")
        self.assertLessEqual(noon["exp"], 0.25, "exposure above 0.25 at noon washes the stone out")
        self.assertGreaterEqual(noon["top"][0], noon["top"][2] + 20, "the noon sky shift must stay warm")

    def test_midnight_is_dark_but_readable(self) -> None:
        midnight = [r for r in keys(self.src) if r["h"] == 0.0][0]
        self.assertGreaterEqual(midnight["b"], 0.9, "below 0.9 the village disappears")
        self.assertGreaterEqual(min(midnight["out"]), 70, "outdoor ambient must still light the paths and walls")
        self.assertGreaterEqual(min(midnight["amb"]), 45, "ambient must not fall to black")

    def test_every_daylight_hour_keeps_the_warm_palette(self) -> None:
        for row in keys(self.src):
            if 6.0 <= row["h"] <= 20.0:
                r, g, b = row["top"]
                self.assertGreaterEqual(r, g, f"hour {row['h']} lost its warm shift")
                self.assertGreaterEqual(g, b, f"hour {row['h']} shifted cold")

    def test_the_underground_baseline_was_never_the_surface_look(self) -> None:
        midnight = [r for r in keys(self.src) if r["h"] == 0.0][0]
        self.assertGreater(midnight["b"], 0.22, "the old underground brightness must not be the surface night")


class Performance(unittest.TestCase):
    def setUp(self) -> None:
        self.src = text(DAY)

    def test_updates_are_throttled_and_not_per_frame(self) -> None:
        step = float(re.search(r"DayCycle\.STEP_SECONDS = ([0-9.]+)", self.src).group(1))
        self.assertGreaterEqual(step, 0.2, "more than five writes a second is wasted work")
        self.assertLessEqual(step, 1.0, "the light must still move smoothly")
        self.assertIn("if accrued < DayCycle.STEP_SECONDS then", self.src)

    def test_nothing_is_written_when_nothing_changed(self) -> None:
        self.assertIn("if not force and sig == lastSignature and not drift then", self.src)
        self.assertIn("return false", self.src)

    def test_another_write_after_the_cycle_is_repaired(self) -> None:
        """AreaLight wrote 19.0 and 0.22 after the cycle and the surface stayed night for ever."""
        self.assertIn("local drift = math.abs(Lighting.Brightness - p.brightness) > 0.01", self.src)
        self.assertIn("or math.abs(Lighting.ClockTime - p.hour) > 0.03", self.src)

    def test_the_loop_can_be_stopped(self) -> None:
        self.assertIn("function DayCycle.stop()", self.src)
        self.assertIn("connection:Disconnect()", self.src)


class CaptureRig(unittest.TestCase):
    def setUp(self) -> None:
        self.src = text(DAY)

    def test_the_rig_can_hold_any_hour(self) -> None:
        self.assertIn('DayCycle.HOLD_ATTRIBUTE = "HG_HoldHour"', self.src)
        self.assertIn("function DayCycle.setHour(hour, hold)", self.src)
        self.assertIn("workspace:SetAttribute(DayCycle.HOLD_ATTRIBUTE, hourNow)", self.src)

    def test_a_held_hour_is_read_every_tick(self) -> None:
        self.assertIn("local held = tonumber(workspace:GetAttribute(DayCycle.HOLD_ATTRIBUTE))", self.src)

    def test_the_hour_now_showing_is_readable(self) -> None:
        self.assertIn('DayCycle.HOUR_ATTRIBUTE = "HG_Hour"', self.src)
        self.assertIn("workspace:SetAttribute(DayCycle.HOUR_ATTRIBUTE", self.src)

    def test_the_capture_tool_exists_and_uses_the_attribute(self) -> None:
        tool = BETA / "tools" / "dayhours.py"
        self.assertTrue(tool.exists(), "the proof shots need a tool")
        body = tool.read_text(encoding="utf-8")
        self.assertIn("HG_HoldHour", body)
        for hour in ("8.0", "12.0", "18.1", "0.5"):
            self.assertIn(hour, body, "the four proof hours must be named")


class UndergroundStaysDark(unittest.TestCase):
    """Pass 135: one light for everyone. The surface is DayCycle's, the workings are ZoneLight's.

    History this class now enforces: pass 113 put the dark pass on the client and the server overwrote it;
    pass 114 moved it to the server and one player in the pit darkened the sky for everyone; pass 123 moved
    it back to the client, which is what made two players see two different skies. Pass 135 gives the light
    to the server alone: one zone switch everyone sees, and no client write at all.
    """

    def setUp(self) -> None:
        self.zone = text(ZONE)

    def test_the_dark_preset_is_the_same_numbers(self) -> None:
        src = self.zone
        self.assertIn("clock = 19.0", src, "the mine look must not follow the surface clock")
        self.assertIn("brightness = 0.22", src)
        self.assertIn("ambient = { 16, 16, 22 }", src)
        self.assertIn("outdoor = { 14, 16, 24 }", src)

    def test_the_server_never_darkens_the_sky_by_height(self) -> None:
        src = code_only(text(DAY))
        self.assertNotIn("anyoneUnderground", src, "the global Y test must not come back")
        self.assertNotIn("applyUnderground", src)
        self.assertNotIn("root.Position.Y <", src, "no player's height may drive the shared sky")

    def test_the_zone_is_a_volume_not_a_height(self) -> None:
        self.assertIn("Zones.contains(z.volume, point)", self.zone)
        self.assertIn("buildVolumes()", self.zone)
        zones = text(BETA / "src" / "shared" / "Zones.luau")
        self.assertIn("volumes", zones)
        self.assertIn("function Zones.contains", zones)
        self.assertIn('"cavern"', zones)
        self.assertIn('"mine"', zones)

    def test_the_dark_pass_is_reapplied_after_a_server_write(self) -> None:
        self.assertIn("Lighting.ClockTime = preset.clock", self.zone, "the server applies the dark preset")
        self.assertIn("local drift =", self.zone, "another writer must be repaired")
        self.assertIn("applyPreset(here)", self.zone)

    def test_the_surface_light_is_taken_back_when_the_last_player_leaves(self) -> None:
        self.assertIn("DayCycle.apply(DayCycle.hour(), true)", self.zone)
        self.assertNotIn('workspace:SetAttribute("HG_Sky"', text(DAY),
                         "the dictionary attribute threw on every tick; the surface look is not published")

    def test_no_client_file_writes_the_light(self) -> None:
        for path in sorted((BETA / "src" / "client").glob("*.luau")):
            src = code_only(text(path))
            for prop in ("ClockTime", "Brightness", "Ambient", "OutdoorAmbient"):
                self.assertNotIn(f"Lighting.{prop} =", src, f"{path.name} writes the light per player")

    def test_the_client_keeps_the_zone_report(self) -> None:
        src = text(UNDER)
        self.assertIn("HG_Zone", src, "the HUD still needs the zone this player is in")
        self.assertIn("Zones.of(position", src)
        self.assertNotIn("SetAttribute(\"HG_Underground\"", src)


class NothingDeleted(unittest.TestCase):
    def test_the_cycle_hides_nothing_and_removes_nothing(self) -> None:
        for path in (DAY, UNDER):
            self.assertNotIn(":Destroy()", text(path), f"{path.name} must not delete anything")

    def test_the_old_fixed_dusk_is_gone(self) -> None:
        src = text(LOOK)
        self.assertNotIn("Lighting.ClockTime = 18.1", src, "the fallback dusk was a second surface writer")
        self.assertIn("cycle.start()", src, "the look must start the cycle when the module is there")


if __name__ == "__main__":
    unittest.main()
