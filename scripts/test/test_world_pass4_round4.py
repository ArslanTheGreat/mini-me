"""World pass 4 round 4: BETA FallRig.start must be guarded against double starts."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "FallRig.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "FallRig.luau"


class FallRigStartTest(unittest.TestCase):
    def test_beta_start_has_once_guard_before_build(self) -> None:
        src = BETA.read_text(encoding="utf-8")
        self.assertTrue("local started = false" in src, "beta FallRig needs started flag")
        start = src.index("function FallRig.start()")
        block = src[start:]
        self.assertTrue("if started then" in block, "beta start needs early return guard")
        self.assertTrue("started = true" in block, "beta start must flip started")
        self.assertLess(block.index("if started then"), block.index("started = true"), "guard must precede set")
        self.assertLess(block.index("started = true"), block.index("FallRig.build()"), "set must precede build")

    def test_map_place_guard_stays_map_only(self) -> None:
        beta = BETA.read_text(encoding="utf-8")
        mp = MAP.read_text(encoding="utf-8")
        self.assertTrue("HG_Beta_PlaceInfo" not in beta, "BETA must not carry map-only place guard")
        self.assertTrue("HG_Beta_PlaceInfo" in mp, "map keeps its place guard")
        self.assertTrue("if started then" in mp, "map keeps started guard")
        self.assertTrue("function FallRig.build()" in beta, "BETA build contract stays")


if __name__ == "__main__":
    unittest.main()
