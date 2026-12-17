"""Pass 13 round 8: GirlUltimate.watch keeps watching[model] forever after the model is removed, so a removed model is never unwatched."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server/GirlUltimate.luau"

@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass13Round8(unittest.TestCase):
    def setUp(self) -> None:
        raw = SRC.read_text(encoding="utf-8")
        self.watch = raw[raw.index("local function watch(model"):raw.index("local function watchWorld")]

    def test_watch_connects_ancestry_cleanup(self) -> None:
        self.assertIn("model.AncestryChanged:Connect", self.watch)
        self.assertLess(self.watch.index("watching[model] = true"), self.watch.index("model.AncestryChanged:Connect"))
        self.assertLess(self.watch.index("model.AncestryChanged:Connect"), self.watch.index("GetAttributeChangedSignal"))

    def test_removed_model_clears_the_watching_entry(self) -> None:
        self.assertIn("watching[model] = nil", self.watch)
        self.assertIn("if not parent then", self.watch)

    def test_removed_model_can_be_watched_again_simulation(self) -> None:
        self.assertIn("watching[model] = nil", self.watch)
        watching = {}
        def watch(model):
            if watching.get(model):
                return False
            watching[model] = True
            return True
        def removed(model):
            watching[model] = None
        self.assertTrue(watch("m1"))
        self.assertFalse(watch("m1"))
        removed("m1")
        self.assertTrue(watch("m1"))


if __name__ == "__main__":
    unittest.main()
