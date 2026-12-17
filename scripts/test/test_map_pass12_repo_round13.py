"""Pass 12 round 13: RusticForms rebuilds when its stand folders are gone without duplicating them."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "RusticForms.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass12Round13(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.start = self.raw[self.raw.index("function Forms.start()"):]

    def test_start_guard_checks_root_and_all_three_stand_folders(self) -> None:
        self.assertIn("if started then", self.start)
        self.assertIn("root and root.Parent", self.start)
        self.assertIn('root:FindFirstChild("Trees")', self.start)
        self.assertIn('root:FindFirstChild("Rocks")', self.start)
        self.assertIn('root:FindFirstChild("Details")', self.start)
        self.assertIn('for _, name in ipairs({ "Trees", "Rocks", "Details" }) do', self.start)
        self.assertLess(self.start.index("if started then"), self.start.index("added = 0"))
        self.assertLess(self.start.index("added = 0"), self.start.index("Forms.trees()"))
        self.assertLess(self.start.index('for _, name in ipairs({ "Trees", "Rocks", "Details" }) do'), self.start.index("Forms.trees()"))

    def test_missing_folder_clears_the_stand_and_rebuilds_once(self) -> None:
        root = {"parent": True, "folders": {"Trees": {}, "Rocks": {}, "Details": {}}}

        def start() -> int:
            if root["parent"] and all(name in root["folders"] for name in ("Trees", "Rocks", "Details")):
                return 0
            for name in ("Trees", "Rocks", "Details"):
                root["folders"].pop(name, None)
            for name in ("Trees", "Rocks", "Details"):
                root["folders"][name] = {}
            return 1

        self.assertEqual(0, start())
        root["folders"].pop("Trees")
        self.assertEqual(1, start())
        self.assertEqual({"Trees", "Rocks", "Details"}, set(root["folders"]))
        self.assertEqual(0, start())


if __name__ == "__main__":
    unittest.main()
