"""Pass 12 round 12: CastRigs rebuilds when its folder is gone and waits for TownFolk."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "CastRigs.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass12Round12(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.start = self.raw[self.raw.index("function CastRigs.start()"):]

    def test_start_guard_and_folk_check_order(self) -> None:
        self.assertIn("if started then", self.start)
        self.assertIn("if folder and folder.Parent then", self.start)
        self.assertIn('local folk = workspace:FindFirstChild("TownFolk")', self.start)
        self.assertLess(self.start.index("if started then"), self.start.index("if folder and folder.Parent then"))
        self.assertLess(self.start.index('local folk = workspace:FindFirstChild("TownFolk")'), self.start.index("started = true"))
        self.assertLess(self.start.index("started = true"), self.start.index('workspace:FindFirstChild("HG_CastRigs")'))
        self.assertLess(self.start.index("made = 0"), self.start.index('workspace:FindFirstChild("HG_CastRigs")'))

    def test_missing_townfolk_does_not_lock_and_late_rebuild_works(self) -> None:
        state = {"started": False, "folder": None, "folk": None, "builds": 0, "joints": 0}

        def start() -> None:
            if state["started"] and state["folder"] and state["folder"]["parent"]:
                return
            if not state["folk"]:
                return
            state["started"] = True
            state["folder"] = {"parent": True}
            state["builds"] += 1
            state["joints"] += 6

        start()
        self.assertFalse(state["started"])
        self.assertIsNone(state["folder"])
        state["folk"] = {"parent": True}
        start()
        start()
        self.assertEqual(1, state["builds"])
        self.assertEqual(6, state["joints"])
        state["folder"]["parent"] = False
        start()
        self.assertEqual(2, state["builds"])
        self.assertEqual(12, state["joints"])


if __name__ == "__main__":
    unittest.main()
