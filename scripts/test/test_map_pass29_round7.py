"""Map audit pass 29 round 7: Clutter.distToSegment does vector math on non-Vector3 points (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass29Round7(unittest.TestCase):
    def test_dist_to_segment_vector_guard(self) -> None:
        for raw in pair("Clutter"):
            block = raw[raw.index("local function distToSegment(p, a, b)"):raw.index("local function blocked(pos)")]
            # World pass 17 round 16: the guard also rejects non-finite vectors through the finite helper.
            self.assertIn('if typeof(p) ~= "Vector3" or typeof(a) ~= "Vector3" or typeof(b) ~= "Vector3" or not finite(p) or not finite(a) or not finite(b) then', block)
            self.assertIn("local function finite(v)", block)
            self.assertIn("return math.huge", block)

if __name__ == "__main__":
    unittest.main()
