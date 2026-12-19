"""Map audit pass 31 round 13: CreatureSkin.dress calls GetAttribute on a bad model or non-string kind (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems" / "Server"

class MapPass31Round13(unittest.TestCase):
    def test_dress_guard(self) -> None:
        raw = (SRC / "CreatureSkin.luau").read_text(encoding="utf-8")
        block = raw[raw.index('local function dress('):raw.index('local function scan()')]
        self.assertIn('if typeof(model) ~= "Instance" or type(kind) ~= "string" then', block)
        self.assertLess(block.index('if typeof(model) ~= "Instance" or type(kind) ~= "string" then'), block.index('model:GetAttribute("Skinned")'), block)
        self.assertIn('return', block)
        self.assertLess(block.index('return'), block.index('model:GetAttribute("Skinned")'), block)


if __name__ == "__main__":
    unittest.main()
