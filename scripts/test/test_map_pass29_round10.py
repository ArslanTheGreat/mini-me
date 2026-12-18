"""Map audit pass 29 round 10: Clutter.clusterOn trusts a non-function builder and non-Vector3 pos (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass29Round10(unittest.TestCase):
    def test_cluster_on_fn_and_pos_guard(self) -> None:
        for raw in pair("Clutter"):
            block = raw[raw.index("local function clusterOn(fn, pos, face, s, seat, ...)"):raw.index("local function cluster(fn, pos, face, s, ...)")]
            self.assertIn('if type(fn) ~= "function" or typeof(pos) ~= "Vector3" or type(face) ~= "number" or face ~= face or math.abs(face) == math.huge then', block)
            self.assertIn("return 0", block[:block.index("return 0")+12])
            self.assertLess(block.index('type(fn) ~= "function"'), block.index("blocked(pos)"), block)

if __name__ == "__main__":
    unittest.main()
