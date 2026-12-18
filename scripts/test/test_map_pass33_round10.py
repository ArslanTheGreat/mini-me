"""Map audit pass 33 round 10: DebugProbe.loop state concatenates a non-string tag (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass33Round10(unittest.TestCase):
    def test_debug_loop_state_guard(self) -> None:
        for raw in pair("DebugProbe"):
            block = raw[raw.index('function Probe.loop()'):raw.index('-- ---------------------------------------------------------------- pass 81: the route on foot')]
            self.assertIn('if type(tag) ~= "string" then', block)
            self.assertLess(block.index('if type(tag) ~= "string" then'), block.index('local p = profile()'), block)
            self.assertIn('tag = tostring(tag)', block)
            self.assertLess(block.index('tag = tostring(tag)'), block.index('local p = profile()'), block)


if __name__ == "__main__":
    unittest.main()
