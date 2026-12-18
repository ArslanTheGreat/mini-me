"""Pass 3 round 3: travel door rift blades turn about the centre of the oval in all three places."""

from __future__ import annotations

import math
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
DOORS = SRC / "server" / "TravelDoors.luau"
CONFIG = SRC / "shared" / "Config.luau"


class MapPass3Round3(unittest.TestCase):
    def setUp(self) -> None:
        self.src = DOORS.read_text(encoding="utf-8")
        self.config = CONFIG.read_text(encoding="utf-8")

    def test_blade_turn_uses_the_oval_centre_not_blade1(self) -> None:
        turn = self.src[self.src.index('local turn = model:FindFirstChild("RiftTurn")'):
                        self.src.index("-- a bright rim on the oval")]
        self.assertNotIn('turn.PrimaryPart = turn:FindFirstChild("Blade1")', self.src)
        self.assertIn("turn.PrimaryPart = nil", turn)
        self.assertIn("turn.WorldPivot = bandCentre", turn)
        self.assertIn("r.turn:PivotTo(r.centre * CFrame.Angles(0, 0, r.angle))", self.src)

    def test_pivot_to_keeps_both_blades_on_the_rim_at_every_angle(self) -> None:
        # opening height 8.00, blade offset from the centre = 8.00 / 2 - 1.4 = 2.60 studs
        offset = 8.00 / 2 - 1.4
        self.assertAlmostEqual(2.6, offset)

        def blade_positions(angle_deg: float, use_primary: bool) -> list[tuple[float, float]]:
            a = math.radians(angle_deg)
            cx, cy = 0.0, 4.40
            # blade 1 starts at centre + (0, +offset), blade 2 at centre + (0, -offset)
            initial = [(cx, cy + offset), (cx, cy - offset)]

            def rot(vx: float, vy: float) -> tuple[float, float]:
                return (vx * math.cos(a) - vy * math.sin(a), vx * math.sin(a) + vy * math.cos(a))

            if use_primary:
                # PrimaryPart = Blade1: PivotTo sets Blade1 itself to the target CFrame at the
                # centre, and Blade2 keeps its old offset (0, -2*offset) rotated by the new pivot.
                r2 = rot(initial[1][0] - initial[0][0], initial[1][1] - initial[0][1])
                return [(cx, cy), (cx + r2[0], cy + r2[1])]
            # WorldPivot = bandCentre: the pivot stays at the centre of the oval, so every part
            # keeps its radius while the pair turns.
            return [(cx + rot(x - cx, y - cy)[0], cy + rot(x - cx, y - cy)[1])
                    for x, y in initial]

        for angle in (0.0, 18.0, 90.0, 180.0, 287.0):
            old = blade_positions(angle, True)
            self.assertAlmostEqual(4.40, old[0][1], places=6,
                                   msg="with PrimaryPart=Blade1 the first blade snaps to the centre")
            self.assertAlmostEqual(0.0, old[0][0], places=6)
            self.assertNotAlmostEqual(offset, math.hypot(old[1][0], old[1][1] - 4.40), places=2,
                                      msg="with PrimaryPart the second blade is not at rim radius either")
            new = blade_positions(angle, False)
            for x, y in new:
                r = math.hypot(x - 0.0, y - 4.40)
                self.assertAlmostEqual(offset, r, places=6, msg=f"blade off the rim at {angle} deg")
            # the two blades stay 180 degrees apart at the rim.
            self.assertAlmostEqual(-new[0][0], new[1][0], places=6)
            self.assertAlmostEqual(8.80, new[0][1] + new[1][1], places=6)

    def test_all_three_places_share_the_fixed_door_builder(self) -> None:
        self.assertIn('local byPlace = if type(Cfg.byPlace) == "table" then Cfg.byPlace else {}', self.src)
        self.assertIn("local layout = byPlace[game.PlaceId]", self.src)
        self.assertIn('if type(layout) ~= "table" then', self.src)
        self.assertIn('if not layout then', self.src)
        self.assertIn('if type(layout.doors) ~= "table" then', self.src)
        block = self.src[self.src.index("byPlace = {"):self.src.index("\n\twidth = 8")]
        self.assertIn("[Places.Wellmouth] = {", block)
        self.assertIn("[Places.HollowLanterns] = {", block)
        self.assertIn("[Places.LostMeridian] = {", block)
        for key in ("HollowLanterns", "LostMeridian"):
            self.assertIn('key = "%s"' % key, block)
            self.assertIn('key = "Wellmouth"', block)
        self.assertEqual(block.count("{ key = "), 6, "two doors in each of the three places")
        self.assertIn('if script:IsA("Script") then', self.src, "each map place starts its own doors")
        self.assertIn("for index, door in ipairs(layout.doors) do", self.src)
        for place_id in ("102583151469622", "107283362385679", "86033568702773"):
            self.assertIn(place_id, self.config)


if __name__ == "__main__":
    unittest.main()
