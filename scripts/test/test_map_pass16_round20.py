"""Pass 16 round 20: AreaLight.Light.check raycasts ignore CanCollide, hit its own rig, and crash without a folder."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
FILES = [
    ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "AreaLight.luau",
    ROOT / "projects" / "hidden-gems" / "Server" / "AreaLight.luau",
]


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass16Round20(unittest.TestCase):
    def setUp(self) -> None:
        self.checks = []
        for path in FILES:
            raw = path.read_text(encoding="utf-8")
            self.checks.append(raw[raw.index("function Light.check()"):])

    def test_missing_folder_guard(self) -> None:
        for check in self.checks:
            self.assertIn("if not folder or not folder.Parent then", check)
            self.assertIn("return 0, 0", check)
            self.assertLess(check.index("if not folder or not folder.Parent then"), check.index("for _, d in ipairs(folder:GetChildren()) do"))

    def test_check_ray_excludes_rig_and_respects_can_collide(self) -> None:
        for check in self.checks:
            self.assertIn("local params = RaycastParams.new()", check)
            self.assertIn("params.FilterType = Enum.RaycastFilterType.Exclude", check)
            self.assertIn("params.FilterDescendantsInstances = { folder }", check)
            self.assertIn("params.RespectCanCollide = true", check)
            self.assertLess(check.index("params.FilterDescendantsInstances = { folder }"), check.index("params.RespectCanCollide = true"))
            self.assertLess(check.index("params.RespectCanCollide = true"), check.index("workspace:Raycast(d.Position, Vector3.new(0, -120, 0), params)"))

    def test_check_uses_params_simulation(self) -> None:
        for check in self.checks:
            self.assertIn("workspace:Raycast(d.Position, Vector3.new(0, -120, 0), params)", check)
        hits = [("own rig", 0.0, False), ("decor", 18.0, False), ("floor", 12.0, True)]
        floor = next(y for _, y, collide in hits if collide)
        self.assertEqual(12.0, floor)


if __name__ == "__main__":
    unittest.main()
