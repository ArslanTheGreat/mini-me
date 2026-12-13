"""Landing tiers, fall damage and the health flash, offline: the rules only, no engine and no place.

The rules live in `src/shared/Landing.luau`. This file reads the numbers out of that module's `CFG`, mirrors the pure
functions (`classify`, `effect`, `damage`, `flash`, `heightFor`) and the death guard, and tests each tier in and out
of range, the damage at the line and at the cap, no damage below medium, one flash per hit and none on a heal, one
death counted per death, and the whole thing doing nothing with its flag off.
"""

from __future__ import annotations

import math
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MODULE = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "Landing.luau"
TEXT = MODULE.read_text(encoding="utf-8")


def num(pattern: str) -> float:
    match = re.search(pattern, TEXT)
    assert match, pattern
    return float(match.group(1))


CFG = {
    "on": re.search(r"on = (true|false),", TEXT).group(1) == "true",
    "small": num(r"small = ([\d.]+),"),
    "medium": num(r"medium = ([\d.]+),"),
    "settle": [num(r"settle = \{ small = ([\d.]+)"),
               num(r"settle = \{ small = [\d.]+, medium = ([\d.]+)"),
               num(r"settle = \{ small = [\d.]+, medium = [\d.]+, heavy = ([\d.]+)")],
    "crouch": [num(r"crouch = \{ small = ([\d.]+)"),
               num(r"crouch = \{ small = [\d.]+, medium = ([\d.]+)"),
               num(r"crouch = \{ small = [\d.]+, medium = [\d.]+, heavy = ([\d.]+)")],
    "puffs": [int(num(r"puffs = \{ small = (\d+)")),
              int(num(r"puffs = \{ small = \d+, medium = (\d+)")),
              int(num(r"puffs = \{ small = \d+, medium = \d+, heavy = (\d+)") )],
    "cameraDip": [num(r"cameraDip = \{ small = ([\d.]+)"),
                  num(r"cameraDip = \{ small = [\d.]+, medium = ([\d.]+)"),
                  num(r"cameraDip = \{ small = [\d.]+, medium = [\d.]+, heavy = ([\d.]+)")],
    "damage": {
        "atLine": num(r"damage = \{ atLine = ([\d.]+)"),
        "slope": num(r"damage = \{ atLine = [\d.]+, slope = ([\d.]+)"),
        "cap": num(r"damage = \{ atLine = [\d.]+, slope = [\d.]+, cap = ([\d.]+)"),
        "from": num(r"damage = \{ atLine = [\d.]+, slope = [\d.]+, cap = [\d.]+, from = ([\d.]+)"),
    },
    "flash": {
        "time": num(r"flash = \{ time = ([\d.]+)"),
        "lowest": num(r"flash = \{ time = [\d.]+, lowest = ([\d.]+)"),
        "full": num(r"flash = \{ time = [\d.]+, lowest = [\d.]+, full = ([\d.]+)"),
        "colour": [int(n) for n in re.search(r"colour = \{ (\d+), (\d+), (\d+) \}", TEXT).groups()],
    },
    "death": {
        "respawn": num(r"death = \{ respawn = ([\d.]+)"),
        "burst": int(num(r"death = \{ respawn = [\d.]+, burst = (\d+)")),
        "key": re.search(r'death = \{ respawn = [\d.]+, burst = \d+, key = "(\w+)"', TEXT).group(1),
    },
}

TIERS = ["none", "small", "medium", "heavy"]


def classify(speed: float, cfg: dict | None = None) -> str:
    C = cfg or CFG
    if not C["on"]:
        return "none"
    s = abs(speed)
    if s >= C["medium"]:
        return "heavy"
    if s >= C["small"]:
        return "medium"
    return "small"


def effect(tier: str, cfg: dict | None = None) -> dict:
    C = cfg or CFG
    if tier == "none" or not C["on"]:
        return {"settle": 0.0, "crouch": 0.0, "puffs": 0, "cameraDip": 0.0}
    index = {"small": 0, "medium": 1, "heavy": 2}[tier]
    return {"settle": C["settle"][index], "crouch": C["crouch"][index], "puffs": C["puffs"][index],
            "cameraDip": C["cameraDip"][index]}


def damage(speed: float, cfg: dict | None = None) -> float:
    C = cfg or CFG
    if not C["on"]:
        return 0.0
    s = abs(speed)
    if s < C["damage"]["from"]:
        return 0.0
    return min(C["damage"]["cap"], C["damage"]["atLine"] + (s - C["damage"]["from"]) * C["damage"]["slope"])


def flash(before, after, cfg: dict | None = None):
    C = cfg or CFG
    if not C["on"] or before is None or after is None:
        return None
    drop = before - after
    if drop <= 0:
        return None
    return {"strength": max(C["flash"]["lowest"], min(1.0, drop / C["flash"]["full"])),
            "time": C["flash"]["time"], "colour": C["flash"]["colour"]}


def height_for(speed: float) -> float:
    return (abs(speed) ** 2) / (2 * 196.2)


class DeathWatch:
    """The guard in `Landing.died`: one death per fall, however many times the signal arrives."""

    def __init__(self) -> None:
        self.dying = False
        self.deaths = 0

    def died(self, cfg: dict | None = None) -> int | None:
        C = cfg or CFG
        if not C["on"] or self.dying:
            return None
        self.dying = True
        self.deaths += 1
        return self.deaths

    def respawn(self) -> None:
        self.dying = False


def off() -> dict:
    cfg = {k: (dict(v) if isinstance(v, dict) else (list(v) if isinstance(v, list) else v)) for k, v in CFG.items()}
    cfg["on"] = False
    return cfg


class LandingTest(unittest.TestCase):
    def test_the_numbers_are_what_the_doc_says(self) -> None:
        self.assertEqual(50.0, CFG["small"])
        self.assertEqual(87.0, CFG["medium"])
        self.assertEqual(0.45, CFG["flash"]["time"])
        self.assertEqual(60.0, CFG["damage"]["cap"])
        self.assertEqual("deaths", CFG["death"]["key"])
        # the heavy line is the speed from three times the jump height, on this place's gravity
        jump_speed, gravity = 50.0, 196.2
        jump_height = jump_speed ** 2 / (2 * gravity)
        self.assertAlmostEqual(86.6, math.sqrt(2 * gravity * 3 * jump_height), delta=0.2)
        self.assertAlmostEqual(CFG["medium"], math.sqrt(2 * gravity * 3 * jump_height), delta=0.5,
                               msg="the heavy line should be the three-jump-height fall")

    # 1. tiers in and out of range
    def test_each_tiers_speed_in_and_out_of_range(self) -> None:
        self.assertEqual("small", classify(0))
        self.assertEqual("small", classify(49.9))
        self.assertEqual("medium", classify(50))
        self.assertEqual("medium", classify(86.9))
        self.assertEqual("heavy", classify(87))
        self.assertEqual("heavy", classify(300))

    def test_each_tier_does_its_own_thing(self) -> None:
        small, medium, heavy = effect("small"), effect("medium"), effect("heavy")
        self.assertEqual(0, small["puffs"])
        self.assertEqual(0.0, small["cameraDip"])
        self.assertGreater(medium["settle"], small["settle"])
        self.assertEqual(1, medium["puffs"])
        self.assertGreater(heavy["crouch"], medium["crouch"])
        self.assertEqual(2, heavy["puffs"])
        self.assertGreater(heavy["cameraDip"], 0.0, "the heavy landing dips the camera")
        self.assertEqual({"settle": 0.0, "crouch": 0.0, "puffs": 0, "cameraDip": 0.0}, effect("none"))

    # 2. fall damage
    def test_damage_at_the_line_and_above_it(self) -> None:
        self.assertEqual(CFG["damage"]["atLine"], damage(CFG["damage"]["from"]))
        self.assertAlmostEqual(CFG["damage"]["atLine"] + 10 * CFG["damage"]["slope"], damage(97))

    def test_damage_stops_at_the_cap(self) -> None:
        cap_at = CFG["damage"]["from"] + (CFG["damage"]["cap"] - CFG["damage"]["atLine"]) / CFG["damage"]["slope"]
        self.assertAlmostEqual(CFG["damage"]["cap"], damage(cap_at), places=6)
        self.assertEqual(CFG["damage"]["cap"], damage(400))
        self.assertLess(CFG["damage"]["cap"], 100, "one fall must never take a full bar to zero")
        self.assertAlmostEqual(109.2, height_for(207), delta=1.0, msg="the cap is about a 109 stud fall")

    def test_no_damage_below_medium(self) -> None:
        for speed in (0, 10, 49, 50, 70, 86, 86.9):
            self.assertEqual(0.0, damage(speed), f"{speed} must not hurt")

    # 3. the flash
    def test_one_flash_per_hit_and_none_on_a_heal(self) -> None:
        pulse = flash(100, 80)
        self.assertIsNotNone(pulse)
        self.assertEqual(CFG["flash"]["time"], pulse["time"])
        self.assertIsNone(flash(80, 100), "a heal shows nothing")
        self.assertIsNone(flash(100, 100), "the same health shows nothing")

    def test_the_flash_is_stronger_for_a_bigger_hit_and_never_off_the_scale(self) -> None:
        small = flash(100, 95)["strength"]
        big = flash(100, 30)["strength"]
        self.assertLess(small, big)
        self.assertGreaterEqual(small, CFG["flash"]["lowest"], "even a small hit shows")
        self.assertLessEqual(big, 1.0, "the pulse never goes past full")
        self.assertEqual(1.0, flash(100, 0)["strength"])

    # 4. death
    def test_the_counter_goes_up_exactly_once_per_death(self) -> None:
        watch = DeathWatch()
        self.assertEqual(1, watch.died())
        self.assertIsNone(watch.died(), "a second signal in the same death must not count")
        self.assertIsNone(watch.died())
        watch.respawn()
        self.assertEqual(2, watch.died(), "the next death counts once")

    def test_the_counter_rides_the_existing_profile_not_a_new_store(self) -> None:
        self.assertEqual("deaths", CFG["death"]["key"])
        self.assertIn("profile.deaths", TEXT)
        self.assertIn("Save.save", TEXT)
        self.assertNotIn("GetDataStore", TEXT, "no second store")

    # the flag
    def test_with_the_flag_off_nothing_happens(self) -> None:
        cfg = off()
        self.assertEqual("none", classify(300, cfg))
        self.assertEqual(0.0, damage(300, cfg))
        self.assertEqual({"settle": 0.0, "crouch": 0.0, "puffs": 0, "cameraDip": 0.0}, effect("heavy", cfg))
        self.assertIsNone(flash(100, 10, cfg))
        watch = DeathWatch()
        self.assertIsNone(watch.died(cfg), "no death counted with the flag off")


if __name__ == "__main__":
    unittest.main()
