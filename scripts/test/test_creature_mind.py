#!/usr/bin/env python3
"""Pass 145: the creature mind, the rift, and the locomotion start, read from the Luau source.

The one that matters most is `test_the_player_is_never_a_creature`. Pass 143 found that
`CreatureLife` matched creatures by `KINDS[model.Name]` and the player's own character is named
`Mundane_Lion`, which is a creature kind: the player's rig was frozen (state machine off, walk 0,
jump 0, root anchored). The guard is `belongsToPlayer`, and this test fails if either the collect
path or the rig path loses it.
"""

from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src"
LIFE = BETA / "server" / "CreatureLife.luau"
DOORS = BETA / "server" / "TravelDoors.luau"
LOCO = BETA / "client" / "Locomotion.luau"
LINK = BETA / "client" / "BetaClientLink.luau"


def text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class CreatureMindTest(unittest.TestCase):
    def test_the_player_is_never_a_creature(self) -> None:
        source = text(LIFE)
        self.assertIn("local function belongsToPlayer(model): boolean", source)
        self.assertIn("Players:GetPlayerFromCharacter(model)", source)
        # both paths that can freeze a rig ask the question
        collect = source.split("local function collect()", 1)[1].split("\nend", 1)[0]
        self.assertIn("belongsToPlayer(model)", collect)
        rig = source.split("local function prepareRig(model)", 1)[1].split("\nend", 1)[0]
        self.assertIn("belongsToPlayer(model)", rig)
        self.assertIn("return nil", rig)

    def test_the_mind_flees_at_eight_and_keeps_its_area(self) -> None:
        source = text(LIFE)
        self.assertRegex(source, r"local FLEE_RANGE = 8\n")
        self.assertIn("local function inArea(home, point, range)", source)
        # the step is clamped, not only the target
        self.assertIn("inArea(entry.home, position + delta.Unit * stepLength, kind.range)", source)
        self.assertIn('model:SetAttribute("HG_Range", kind.range)', source)

    def test_a_creature_never_blocks_a_seam(self) -> None:
        source = text(LIFE)
        self.assertIn("local SEAM_CLEAR = 4", source)
        self.assertIn('thing:GetAttribute("SeamTier")', source)
        self.assertIn("local function clearOfSeams(point): boolean", source)
        self.assertIn("local function safeWaypoint(home, range)", source)
        self.assertIn("safeWaypoint(entry.home, kind.range)", source)

    def test_one_loop_drives_every_kind(self) -> None:
        source = text(LIFE)
        # one step function and one heartbeat, not a loop per kind
        self.assertEqual(source.count("local function step(entry, dt, now)"), 1)
        self.assertEqual(source.count("RunService.Heartbeat:Connect"), 1)
        kinds = re.search(r"local KINDS = \{(.*?)\n\}", source, re.S)
        self.assertIsNotNone(kinds)
        assert kinds is not None
        self.assertGreaterEqual(len(re.findall(r"^\t\w+ = \{", kinds.group(1), re.M)), 4)


class RiftTest(unittest.TestCase):
    def test_no_spiral_and_two_blades(self) -> None:
        source = text(DOORS)
        self.assertIn("blades = 2", source)
        self.assertNotIn('"Band" .. i', source)
        self.assertIn('turn.Name = "RiftTurn"', source)
        self.assertIn("RiftSwirl_legacy", source, "the old bands must be set aside, not left on screen")

    def test_the_brightness_step_is_one_step_at_twelve(self) -> None:
        source = text(DOORS)
        near = re.search(r"nearStuds = (\d+)", source)
        rim_far = re.search(r"rimFar = ([0-9.]+)", source)
        rim_near = re.search(r"rimNear = ([0-9.]+)", source)
        floor_far = re.search(r"floorFar = ([0-9.]+)", source)
        floor_near = re.search(r"floorNear = ([0-9.]+)", source)
        self.assertIsNotNone(near)
        assert near and rim_far and rim_near and floor_far and floor_near
        self.assertEqual(int(near.group(1)), 12)
        self.assertAlmostEqual(float(rim_near.group(1)) / float(rim_far.group(1)), 2.5, places=2)
        self.assertAlmostEqual(float(floor_near.group(1)) / float(floor_far.group(1)), 3.0, places=2)
        # the step is applied as a choice, never a slide
        self.assertIn("if near then Cfg.portal.rimNear else Cfg.portal.rimFar", source)
        self.assertIn("if near then Cfg.portal.floorNear else Cfg.portal.floorFar", source)

    def test_each_door_keeps_its_places_colour(self) -> None:
        source = text(DOORS)
        self.assertIn("Color3.fromRGB(255, 196, 96)", source)  # Wellmouth, gold
        self.assertIn("Color3.fromRGB(64, 214, 176)", source)  # Hollow Lanterns, green-teal
        self.assertIn("Color3.fromRGB(126, 112, 255)", source)  # Lost Meridian, blue-violet
        self.assertIn("local colour = (lead and lead.colour) or Cfg.code.gem", source)


class LocomotionStartTest(unittest.TestCase):
    def test_the_module_is_started_by_a_script_that_always_runs(self) -> None:
        self.assertIn('require(script.Parent:WaitForChild("Locomotion", 20))', text(LINK))
        self.assertIn('"HG_MoveStarted"', text(LOCO))

    def test_the_first_build_is_retried(self) -> None:
        source = text(LOCO)
        self.assertIn("for attempt = 1, 5 do", source)
        self.assertIn("task.wait(0.5)", source)
        self.assertIn("ready = build(char)", source)
        self.assertIn("if ready then", source)


if __name__ == "__main__":
    unittest.main()
