"""Pass 19 round 20: map HG_OreDamage ignores the current DamageStage on start and trusts NaN stages."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
ORE = ROOT / "projects" / "hidden-gems" / "Server" / "Top" / "HG_OreDamage.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


class MapPass19Round20(unittest.TestCase):
    def setUp(self) -> None:
        self.source = text(ORE)

    def test_watch_sanitizes_and_applies_current_stage(self) -> None:
        self.assertIn("local function stageOf(trigger)", self.source)
        self.assertIn("raw == nil or raw ~= raw or raw == math.huge or raw == -math.huge", self.source)
        self.assertIn("return math.floor(raw)", self.source)
        block = self.source[self.source.index("local function watch(node)"):self.source.index("local watched = 0")]
        self.assertIn("local function refresh()", block)
        self.assertIn('trigger:GetAttributeChangedSignal("DamageStage"):Connect(refresh)', block)
        self.assertIn("refresh()", block)
        self.assertLess(block.index('trigger:GetAttributeChangedSignal("DamageStage"):Connect(refresh)'), block.rindex("refresh()"))


if __name__ == "__main__":
    unittest.main()
