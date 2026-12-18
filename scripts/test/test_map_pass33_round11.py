"""Map audit pass 33 round 11: DebugProbe.loop2 bondOf reads bond with a bad id (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass33Round11(unittest.TestCase):
    def test_debug_bond_of_guard(self) -> None:
        for raw in pair("DebugProbe"):
            block = raw[raw.index('function Probe.loop2()'):raw.index('return Probe')]
            self.assertIn('if type(id) ~= "string" then', block)
            self.assertLess(block.index('if type(id) ~= "string" then'), block.index('if not mod then'), block)
            self.assertIn('return "?"', block)
            self.assertLess(block.index('return "?"'), block.index('if not mod then'), block)


if __name__ == "__main__":
    unittest.main()
