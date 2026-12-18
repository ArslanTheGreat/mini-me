"""Pass 19 round 19: People.walkLoop trusts malformed waypoints/speed and writes a NaN CFrame after vertical stalls."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "People.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "People.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


class MapPass19Round19(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)

    def test_walk_loop_guard_inputs_and_flat_unit(self) -> None:
        for source in (self.beta, self.map):
            loop = source[source.index("function People.walkLoop"):source.index("People.tracked = tracked")]
            for phrase in (
                'if type(waypoints) ~= "table" or #waypoints < 2 then',
                "local walkSpeed = tonumber(speed) or 5",
                "if walkSpeed ~= walkSpeed or walkSpeed == math.huge or walkSpeed == -math.huge or walkSpeed <= 0 then",
                "walkSpeed = 5",
                "humanoid.WalkSpeed = walkSpeed",
                "CFrame.lookAt(waypoints[1], waypoints[2])",
                "local flatUnit = if flat.Magnitude > 0.1 then flat / flat.Magnitude else nil",
                "entry.humanoid:MoveTo(entry.root.Position + flatUnit * 3)",
                "local step = Vector3.new(here.X + flatUnit.X * 4, target.Y + 2.6, here.Z + flatUnit.Z * 4)",
                "entry.root.CFrame = CFrame.new(step, Vector3.new(target.X, target.Y, target.Z))",
            ):
                self.assertIn(phrase, loop)
            self.assertNotIn("flat.Unit", loop)
            self.assertLess(loop.index('if type(waypoints) ~= "table" or #waypoints < 2 then'), loop.index("root.Anchored = false"))
            self.assertLess(loop.index("if walkSpeed ~= walkSpeed"), loop.index("humanoid.WalkSpeed = walkSpeed"))

    def test_map_copy_matches(self) -> None:
        self.assertEqual(self.map, self.beta)


if __name__ == "__main__":
    unittest.main()
