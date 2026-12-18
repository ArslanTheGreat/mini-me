"""Map audit pass 29 round 13: WorldPaint.isPlain calls IsA and reads Color on a non-Instance (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass29Round13(unittest.TestCase):
    def test_is_plain_instance_guard(self) -> None:
        for raw in pair("WorldPaint"):
            block = raw[raw.index("local function isPlain(d)"):raw.index("local function modeFor(name)")]
            self.assertIn('if typeof(d) ~= "Instance" then', block)
            self.assertLess(block.index('if typeof(d) ~= "Instance" then'), block.index('d:IsA("Terrain")'), block)

if __name__ == "__main__":
    unittest.main()
