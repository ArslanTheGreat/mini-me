"""Pass 19 round 7: SeamFloor trusts a NaN or infinite FloorY attribute and places the slab at NaN."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "SeamFloor.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "SeamFloor.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


class MapPass19Round7(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)

    def test_floor_attribute_is_finite_before_floor_top(self) -> None:
        for source in (self.beta, self.map):
            self.assertIn('local attr = seam.Parent and seam.Parent:GetAttribute("FloorY")', source)
            block = source[source.index('local attr = seam.Parent'):source.index("local floorTop =")]
            guard = "if type(attr) ~= \"number\" or attr ~= attr or attr == math.huge or attr == -math.huge then"
            self.assertIn(guard, block)
            self.assertIn("attr = nil", block)
            self.assertIn("local floorTop = if type(attr) == \"number\" then attr elseif existing then existing else seamPos.Y", source)
            self.assertIn('part("Seam floor", CFrame.new(cx, floorTop - 1.0, cz), Vector3.new(26, 2, 26)', source)

    def test_map_keeps_its_place_guard(self) -> None:
        self.assertIn('mapKey.Value ~= "BETA"', self.map)


if __name__ == "__main__":
    unittest.main()
