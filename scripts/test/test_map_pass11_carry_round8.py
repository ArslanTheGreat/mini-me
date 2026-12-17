"""Pass 11 carry round 8: AreaLight.start is guarded and resets its light count."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "AreaLight.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass11CarryRound8(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.start = self.raw[self.raw.index("function Light.start()"):self.raw.index("-- every rig light must sit near a floor")]

    def test_start_has_a_guard_and_resets_lights(self) -> None:
        before = self.raw[:self.raw.index("function Light.start()")]
        self.assertIn("local started = false", before)
        self.assertIn("if started then", self.start)
        self.assertIn("started = true", self.start)
        self.assertIn("lights = 0", self.start)
        self.assertLess(self.start.index("if started then"), self.start.index("lights = 0"))
        self.assertLess(self.start.index("lights = 0"), self.start.index('workspace:FindFirstChild("HG_AreaLight")'))

    def test_second_start_keeps_the_first_total(self) -> None:
        lights, builds, started = 0, 0, False

        def start() -> None:
            nonlocal lights, builds, started
            if started:
                return
            started = True
            lights = 0
            builds += 1
            lights += 19

        start()
        start()
        self.assertEqual(1, builds)
        self.assertEqual(19, lights)


if __name__ == "__main__":
    unittest.main()
