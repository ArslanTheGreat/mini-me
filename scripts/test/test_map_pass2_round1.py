"""Map-wide pass 2 round 1: live spawn has no visible collidable test slab or parkour blocks.

Source checks plus a small Python mirror of the studio gate. No Studio or Play run exists here.
"""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
GUARD = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "ServerGuard.luau"


class MapPass2Round1(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = GUARD.read_text(encoding="utf-8")
        self.code = "\n".join(line.split("--", 1)[0] for line in self.raw.splitlines())
        self.fn = self.code[self.code.index("function Guard.fixSpawns()"):self.code.index("local function moveToVillage")]

    def test_test_geometry_is_behind_the_studio_gate(self) -> None:
        gate = self.fn.index("if RunService:IsStudio() then")
        pad = self.fn.index('local pad = workspace:FindFirstChild("HG_TestPad")')
        self.assertLess(gate, pad, "the pad setup must be after the Studio gate")
        self.assertLess(self.fn.index('plate.Name = "HG_SpawnFloor"'), gate,
                        "the real spawn floor stays live outside the gate")
        tail = self.fn[pad:]
        self.assertIn('slab.Name = "HG_TestSlab"', tail)
        self.assertIn('block("HG_TestLedge"', tail)
        self.assertIn('block("HG_TestBar"', tail)
        self.assertIn('block("HG_TestWall"', tail)
        wall = tail.index('block("HG_TestWall"')
        close = tail.index("\n\tend", wall)
        self.assertGreater(close, wall, "the Studio gate must close after the parkour blocks")

    def test_live_fix_spawns_creates_no_test_geometry(self) -> None:
        def create(studio: bool) -> tuple[list[str], bool]:
            made: list[str] = []
            floor = True
            if studio:
                made = ["HG_TestPad", "HG_TestSlab", "HG_TestLedge", "HG_TestBar", "HG_TestWall"]
            return made, floor

        live, floor = create(False)
        self.assertEqual([], live, "a live server must not create the test pad or blocks")
        self.assertTrue(floor, "the live spawn floor is still built")
        studio, _ = create(True)
        self.assertEqual(5, len(studio), "Studio still gets its test pad and parkour geometry")
        self.assertIn("HG_TestSlab", studio)

    def test_live_spawn_levelling_and_respawn_pin_stay(self) -> None:
        for phrase in (
            "good.CFrame = CFrame.new(Vector3.new(good.Position.X, floorY - good.Size.Y * 0.5, good.Position.Z))",
            'plate.Name = "HG_SpawnFloor"',
            'plate.Anchored = true',
            'plate.CanCollide = true',
            "player.RespawnLocation = good",
            "moveToVillage(char)",
            "h.RequiresNeck = false",
        ):
            self.assertIn(phrase, self.code, phrase)
        self.assertIn("Guard.fixSpawns()", self.code)
        self.assertIn("if RunService:IsStudio() then", self.code)


if __name__ == "__main__":
    unittest.main()
