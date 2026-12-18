"""Map audit pass 26 round 7: MineAir.hum attaches a Sound to a non-Instance core (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass26Round7(unittest.TestCase):
    def test_hum_core_guard(self) -> None:
        for raw in pair("MineAir"):
            block = raw[raw.index("function MineAir.hum("):raw.index("-- What the one loop costs")]
            self.assertIn('if typeof(core) ~= "Instance" or not core:IsA("BasePart") then', block)
            self.assertLess(block.index('if typeof(core) ~= "Instance"'), block.index('Instance.new("Sound")'))

if __name__ == "__main__":
    unittest.main()
