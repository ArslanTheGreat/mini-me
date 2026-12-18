"""Map audit pass 33 round 15: Nodes.build calls FindFirstChild on a non-Instance root (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass33Round15(unittest.TestCase):
    def test_nodes_build_guard(self) -> None:
        for raw in pair("Nodes"):
            block = raw[raw.index('function Nodes.build(root: any)'):raw.index('return Nodes')]
            self.assertIn('if root ~= nil and typeof(root) ~= "Instance" then', block)
            self.assertLess(block.index('if root ~= nil and typeof(root) ~= "Instance" then'), block.index('local parent = root or workspace'), block)
            self.assertIn('return {}, 0', block)
            self.assertLess(block.index('return {}, 0'), block.index('local parent = root or workspace'), block)


if __name__ == "__main__":
    unittest.main()
