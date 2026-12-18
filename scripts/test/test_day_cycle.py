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
CAVE = BETA / "src" / "shared" / "CaveLight.luau"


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
        # Updated for world pass 15 round 1, source commit e5e2f3d0: the heartbeat guards the
        # HG_HoldHour type before tonumber, so a malformed attribute no longer errors every tick.
        self.assertIn("local rawHeld = workspace:GetAttribute(DayCycle.HOLD_ATTRIBUTE)", self.src)
        self.assertIn('if type(rawHeld) ~= "number" and type(rawHeld) ~= "string" then', self.src)
        self.assertIn("local held = tonumber(rawHeld)", self.src)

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


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class UndergroundStaysDark(unittest.TestCase):
    """The owner's rule of 13 Dec 2026: a cave is dark for the player inside it, on that player's screen.

    The town keeps one shared day and night: DayCycle is the only server writer of the surface, and it
    holds its clock while any player is underground (`workspace.HG_DarkZone`, set by ZoneLight). A cave
    look is a named box measured from the built parts, the smallest box wins, it fades over 0.4 s, and
    exactly one client file writes Lighting - `UndergroundLight.luau` - because a client write stays on
    that client. The six tests that held pass 135's "the server owns the light" were rewritten on
    13 Dec, and each name below says what it now proves.
    """

    def setUp(self) -> None:
        self.zone = text(ZONE)
        self.cave = text(CAVE)
        self.client = text(UNDER)

    def test_every_named_area_has_a_fixed_look_that_no_surface_hour_can_change(self) -> None:
        """CaveLight.PRESETS holds one fixed clock, brightness and ambient row for each area."""
        for area in ("LightZone_Mine", "LightZone_Vault", "LightZone_DeepHall"):
            self.assertIn("%s = {" % area, self.cave, area)
        self.assertEqual(3, self.cave.count("clock = "), "one fixed clock per area, never the hour")
        self.assertNotIn("clock = hour", self.cave, "a cave look must not follow the surface clock")
        self.assertIn("brightness = 0.45", self.cave, "the mine row")
        self.assertIn("ambient = { 34, 34, 42 }", self.cave)
        self.assertIn("outdoor = { 30, 30, 38 }", self.cave)
        self.assertIn("brightness = 0.30", self.cave, "the vault row")
        # Deep hall was retuned 0.50 -> 0.80 in 6d077724 (Hollow Lanterns round 3 cave fade sync);
        # its clock is still the fixed 14.5 row, so no surface hour can change it.
        self.assertIn("brightness = 0.80", self.cave, "the deep hall row")

    def test_the_server_never_darkens_the_sky_by_height(self) -> None:
        src = code_only(text(DAY))
        self.assertNotIn("anyoneUnderground", src, "the global Y test must not come back")
        self.assertNotIn("applyUnderground", src)
        self.assertNotIn("root.Position.Y <", src, "no player's height may drive the shared sky")

    def test_the_cave_area_is_a_measured_box_and_the_smallest_one_wins(self) -> None:
        """An area is a box from CaveLight.measure, picked by volume; a height is never an area."""
        self.assertIn("CaveLight.volume", self.cave)
        self.assertIn("if v < bestVolume then", self.cave, "the smallest box must win")
        self.assertIn("CaveLight.NAMES", self.cave)
        self.assertIn("CaveLight.pick(position, areas)", self.zone, "the server picks from the same boxes")
        self.assertIsNone(re.search(r"\.Y\s*<\s*-?\d", self.cave), "an area is a box, never a height")

    def test_a_cave_player_holds_the_surface_clock_and_the_server_writes_no_cave_light(self) -> None:
        """DayCycle yields while HG_DarkZone is set, and ZoneLight writes no Lighting property."""
        day = text(DAY)
        self.assertIn('if workspace:GetAttribute("HG_DarkZone") then', day)
        self.assertIn("return false", day[day.index("function DayCycle.apply"):],
                      "the surface clock must not write over a cave player's fade")
        self.assertNotIn("Lighting.ClockTime =", self.zone)
        self.assertNotIn("Lighting.Brightness =", self.zone)
        self.assertNotIn("Lighting.Ambient =", self.zone)
        self.assertIn('ZoneLight.DARK_ATTRIBUTE = "HG_DarkZone"', self.zone,
                      "the server reports who is underground, nothing more")

    def test_the_surface_light_is_taken_back_when_the_last_player_leaves(self) -> None:
        self.assertIn("DayCycle.apply(DayCycle.hour(), true)", self.zone)
        self.assertNotIn('workspace:SetAttribute("HG_Sky"', text(DAY),
                         "the dictionary attribute threw on every tick; the surface look is not published")

    def test_the_cave_light_is_the_only_client_file_that_writes_lighting(self) -> None:
        """Every client Lighting write sits in UndergroundLight.luau, so it stays on that one screen."""
        writers = [path.name for path in sorted((BETA / "src" / "client").glob("*.luau"))
                   if re.search(r"\bLighting\.\w+\s*=", code_only(text(path)))]
        self.assertEqual(["UndergroundLight.luau"], writers)
        self.assertIn("Lighting.ClockTime =", self.client, "the cave clock is set on this screen")
        self.assertIn("TweenInfo.new(CaveLight.FADE", self.client, "0.4 s, on this screen")

    def test_the_client_reports_its_own_zone_and_never_darkens_the_shared_sky(self) -> None:
        """The client paints its own screen and publishes its area; HG_DarkZone is the server's."""
        self.assertIn("CaveLight.pick(position", self.client)
        self.assertIn('workspace:SetAttribute("HG_CaveArea", name)', self.client)
        self.assertIn('workspace:SetAttribute("HG_Zone"', self.client, "the HUD still reads the zone")
        self.assertNotIn("HG_DarkZone", code_only(self.client),
                         "the shared dark flag is the server's to set, not this client's")
        self.assertIn('ZoneLight.DARK_ATTRIBUTE = "HG_DarkZone"', self.zone)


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
