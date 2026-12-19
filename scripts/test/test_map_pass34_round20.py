"""Map audit pass 34 round 20: RusticLook.paintTarget walks descendants on a non-Instance folder (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass34Round20(unittest.TestCase):
    def test_look_paint_target_guard(self) -> None:
        for raw in pair("RusticLook"):
            block = raw[raw.index('local function paintTarget(inst)'):raw.index('function Look.repaint()')]
            self.assertIn('if typeof(inst) ~= "Instance" then', block)
            self.assertLess(block.index('if typeof(inst) ~= "Instance" then'), block.index('local changed, matched = 0, 0'), block)
            self.assertIn('return 0, 0', block)
            self.assertLess(block.index('return 0, 0'), block.index('local changed, matched = 0, 0'), block)


if __name__ == "__main__":
    unittest.main()
