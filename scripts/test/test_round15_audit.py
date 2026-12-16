"""Round 15 audit guards: TreeDepthClient ticks slowly, caches canopies, pools leaves and keeps its sound.

Source-level checks only. No Studio or Play read exists in this workspace.
"""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client"
TREES = CLIENT / "TreeDepthClient.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class Round15Audit(unittest.TestCase):
    def test_slow_tick_and_no_tag_walk_per_frame(self) -> None:
        text = read(TREES)
        self.assertIn("local TICK = 0.12", text)
        self.assertIn("if acc < TICK then\n\t\treturn\n\tend", text)
        self.assertEqual(1, text.count('CollectionService:GetTagged("TreeCanopy")'),
                         "the tag list is read once; canopyOver reads the cached table")
        over = text[text.index("local function canopyOver"):text.index("-- Pass 169: 18 leaf slots")]
        self.assertNotIn("GetTagged", over)
        self.assertIn("for p in pairs(canopies) do", over)
        self.assertIn("CollectionService:GetInstanceAddedSignal(\"TreeCanopy\"):Connect(rememberCanopy)", text)
        self.assertIn("CollectionService:GetInstanceRemovedSignal(\"TreeCanopy\"):Connect(forgetCanopy)", text)
        self.assertIn("local function prune()", text)
        self.assertIn("prune()", text[text.index("local function tick(dt)"):])

    def test_leaves_are_a_persistent_pool(self) -> None:
        text = read(TREES)
        self.assertEqual(2, text.count('Instance.new("Part")'),
                         "one leaf part in ensureLeaves and one persistent rustle sound host")
        ensure = text[text.index("local function ensureLeaves()"):text.index("local function burst(at, n)")]
        self.assertEqual(1, ensure.count('Instance.new("Part")'))
        self.assertIn("local LEAF_MAX = 18", text)
        self.assertIn("local function ensureLeaves()", text)
        burst = text[text.index("local function burst(at, n)"):text.index("-- Pass 169: the rustle Sound")]
        self.assertNotIn("Instance.new", burst)
        self.assertNotIn("leaf:Destroy()", burst)
        self.assertIn("if slot.token == token then", burst)

    def test_rustle_sound_has_its_own_persistent_host(self) -> None:
        text = read(TREES)
        for phrase in ('rustleHost.Name = "HG_TreeRustleHost"', "rustle.Parent = rustleHost",
                       "rustleHost.Position = canopy.Position", "rustle:Play()"):
            self.assertIn(phrase, text)
        self.assertNotIn("rustle.Parent = canopy", text,
                         "a destroyed canopy must not take the rustle sound with it")
        self.assertEqual(1, text.count('Instance.new("Sound")'))


if __name__ == "__main__":
    unittest.main()
