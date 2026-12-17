"""Pass 17 round 2: BETA GuidePanel is unbuilt in starter and its shared data modules are missing."""

from __future__ import annotations

import pathlib
import unittest

from scripts.test import test_project_tree as tree_test

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


class MapPass17Round2(unittest.TestCase):
    def test_beta_client_guidepanel_and_starter_only_fieldbag(self) -> None:
        self.assertTrue((BETA / "client" / "GuidePanel.luau").is_file())
        self.assertFalse((BETA / "starter" / "GuidePanel.luau").exists())
        starter = sorted((BETA / "starter").glob("*.luau"))
        self.assertEqual(["FieldBag.luau"], [p.name for p in starter])

    def test_shared_guidebook_and_pools_match_map(self) -> None:
        for name in ("GemkinGuidebook.luau", "GemkinPools.luau"):
            beta = BETA / "shared" / name
            copy = MAP / "Shared" / name
            self.assertTrue(beta.is_file(), name)
            self.assertTrue(copy.is_file(), name)
            self.assertEqual(text(copy), text(beta), name)

    def test_project_tree_has_no_missing_lookups(self) -> None:
        files = tree_test.sources(tree_test.SRC)
        tree = tree_test.project_tree()
        self.assertEqual([], tree_test.project_faults(files, tree))


if __name__ == "__main__":
    unittest.main()
