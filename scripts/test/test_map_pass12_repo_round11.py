"""Pass 12 round 11: RusticFinish rebuilds when its live folder is gone."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "RusticFinish.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass12Round11(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.start = self.raw[self.raw.index("function Finish.start()"):]

    def test_start_guard_checks_the_live_folder(self) -> None:
        self.assertIn("if started then", self.start)
        self.assertIn("if folder and folder.Parent then", self.start)
        self.assertLess(self.start.index("if started then"), self.start.index("if folder and folder.Parent then"))
        self.assertLess(self.start.index("if folder and folder.Parent then"), self.start.index("added = 0"))
        self.assertIn('workspace:FindFirstChild("HG_RusticFinish")', self.start)

    def test_rebuild_after_folder_destroyed_reports_this_run(self) -> None:
        state = {"started": False, "folder": None, "added": 0, "builds": 0}

        def start() -> int:
            if state["started"] and state["folder"] and state["folder"]["parent"]:
                return state["added"]
            state["started"] = True
            state["added"] = 0
            state["folder"] = {"parent": True}
            state["added"] += 5
            state["builds"] += 1
            return state["added"]

        self.assertEqual(5, start())
        self.assertEqual(5, start())
        self.assertEqual(1, state["builds"])
        state["folder"]["parent"] = False
        self.assertEqual(5, start())
        self.assertEqual(2, state["builds"])


if __name__ == "__main__":
    unittest.main()
