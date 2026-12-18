"""Map audit pass 29 round 11: WorldPaint.hashOf reads X/Y/Z on a non-Vector3 point (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass29Round11(unittest.TestCase):
    def test_hash_of_vector_guard(self) -> None:
        for raw in pair("WorldPaint"):
            block = raw[raw.index("local function hashOf(p)"):raw.index("local function luma(c)")]
            self.assertIn('if typeof(p) ~= "Vector3" then', block)
            self.assertIn("return 0", block)

if __name__ == "__main__":
    unittest.main()
