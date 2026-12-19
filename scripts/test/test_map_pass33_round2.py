"""Map audit pass 33 round 2: DebugProbe.line builds a StringValue from non-string text (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass33Round2(unittest.TestCase):
    def test_debug_line_guard(self) -> None:
        for raw in pair("DebugProbe"):
            block = raw[raw.index('local function line(text)'):raw.index('function Probe.dump()')]
            self.assertIn('if type(text) ~= "string" then', block)
            self.assertLess(block.index('if type(text) ~= "string" then'), block.index('lineNo += 1'), block)
            self.assertIn('text = tostring(text)', block)
            self.assertLess(block.index('text = tostring(text)'), block.index('lineNo += 1'), block)


if __name__ == "__main__":
    unittest.main()
