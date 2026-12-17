"""Pass 16 round 4: DeepWell's Portal face and four Rune cubes keep default collision and query on the step."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
FILES = [
    ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "DeepWell.luau",
    ROOT / "projects" / "hidden-gems" / "Server" / "DeepWell.luau",
]


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass16Round4(unittest.TestCase):
    def setUp(self) -> None:
        self.portals = []
        for path in FILES:
            raw = path.read_text(encoding="utf-8")
            self.portals.append(raw[raw.index("local function buildPortal()"):raw.index("-- ---------------------------------------------------------------- the girls")])

    def test_portal_face_is_decorative(self) -> None:
        for portal in self.portals:
            line = next(l for l in portal.splitlines() if '"Portal face"' in l)
            for flag in ("CanCollide = false", "CanQuery = false", "CanTouch = false"):
                self.assertIn(flag, line)
            self.assertIn("Transparency = 0.35", line)

    def test_rune_cubes_are_decorative(self) -> None:
        for portal in self.portals:
            line = next(l for l in portal.splitlines() if 'part(model, "Rune"' in l)
            for flag in ("CanCollide = false", "CanQuery = false", "CanTouch = false"):
                self.assertIn(flag, line)

    def test_ring_and_step_stay_solid(self) -> None:
        for portal in self.portals:
            ring = next(l for l in portal.splitlines() if '"Ring stone"' in l)
            step = next(l for l in portal.splitlines() if '"Portal step"' in l)
            self.assertNotIn("CanCollide = false", ring)
            self.assertNotIn("CanCollide = false", step)


if __name__ == "__main__":
    unittest.main()
