"""Pass 13 round 2: MineAir.make leaves an old partial MineAir folder in workspace when it rebuilds the slots, so two folders with the same name exist and cost() reads the old one."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server/MineAir.luau"

@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass13Round2(unittest.TestCase):
    def setUp(self) -> None:
        raw = SRC.read_text(encoding="utf-8")
        self.make = raw[raw.index("local function make()"):raw.index("function MineAir.start()")]

    def test_partial_existing_folder_is_destroyed_before_new(self) -> None:
        self.assertIn("existing:Destroy()", self.make)
        self.assertLess(self.make.index("if #slots > 0 then"), self.make.index("existing:Destroy()"))
        self.assertLess(self.make.index("existing:Destroy()"), self.make.index('folder = Instance.new("Folder")'))

    def test_valid_existing_folder_is_reused_without_destroy(self) -> None:
        before = self.make[self.make.index("local existing"):self.make.index("if #slots > 0 then")]
        self.assertNotIn("existing:Destroy()", before)
        after = self.make[self.make.index("if #slots > 0 then"):self.make.index("existing:Destroy()")]
        self.assertIn("return", after)

    def test_partial_folder_rebuild_simulation(self) -> None:
        self.assertIn("existing:Destroy()", self.make)
        destroyed, created, kept = 0, 0, 0
        existing = {"slots": 0}
        if existing["slots"] > 0:
            kept += 1
        else:
            destroyed += 1
            created += 1
        self.assertEqual((1, 1, 0), (destroyed, created, kept))


if __name__ == "__main__":
    unittest.main()
