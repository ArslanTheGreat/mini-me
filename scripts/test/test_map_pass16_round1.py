"""Pass 16 round 1: ServerGuard spawn rays ignore CanCollide and seat the pad on non-colliding decor."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
FILES = [
    ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "ServerGuard.luau",
    ROOT / "projects" / "hidden-gems" / "Server" / "ServerGuard.luau",
]


def code(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.replace("\r\n", "\n").splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass16Round1(unittest.TestCase):
    def setUp(self) -> None:
        self.sources = [code(p.read_text(encoding="utf-8")) for p in FILES]
        self.fns = [
            s[s.index("function Guard.fixSpawns()"):s.index("local function moveToVillage")]
            for s in self.sources
        ]

    def test_spawn_ray_respects_can_collide(self) -> None:
        for fn in self.fns:
            self.assertIn("params.RespectCanCollide = true", fn)
            respect = fn.index("params.RespectCanCollide = true")
            self.assertLess(fn.index("params.FilterDescendantsInstances = { good }"), respect)
            self.assertLess(respect, fn.index("workspace:Raycast(good.Position + Vector3.new(0, 12, 0)"))

    def test_both_spawn_rays_use_the_respecting_params(self) -> None:
        for fn in self.fns:
            ray = "workspace:Raycast(good.Position + Vector3.new(0, 12, 0), Vector3.new(0, -60, 0), params)"
            self.assertEqual(2, fn.count(ray))
            self.assertLess(fn.index("params.RespectCanCollide = true"), fn.rindex(ray))

    def test_spawn_floor_is_queryable_and_not_touching(self) -> None:
        for fn in self.fns:
            name = fn.index('plate.Name = "HG_SpawnFloor"')
            self.assertLess(name, fn.index("plate.CanQuery = true"))
            self.assertLess(fn.index("plate.CanQuery = true"), fn.index("plate.CanTouch = false"))
            self.assertLess(fn.index("plate.CanTouch = false"), fn.index("plate.CFrame ="))
            self.assertIn("plate.CanCollide = true", fn)


if __name__ == "__main__":
    unittest.main()
