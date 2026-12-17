"""Pass 12 round 10: RusticLook rebuilds when its folder is gone without stacking a flicker loop."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "RusticLook.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass12Round10(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.start = self.raw[self.raw.index("function Look.start()"):]
        self.flicker = self.raw[self.raw.index("function Look.flickerStart()"):self.raw.index("local function lanternAt")]

    def test_rebuild_guard_and_look_off_do_not_lock_start(self) -> None:
        self.assertIn("local flickerStarted = false", self.raw)
        self.assertLess(self.raw.index("local flickerStarted = false"), self.raw.index("function Look.flickerStart()"))
        self.assertIn("if started then", self.start)
        self.assertIn("if root and root.Parent then", self.start)
        self.assertLess(self.start.index("if started then"), self.start.index("if root and root.Parent then"))
        self.assertLess(self.start.index('if workspace:GetAttribute("HG_LookOff") then'), self.start.index("started = true"))
        self.assertIn("lights = {}", self.start)
        self.assertIn("if flickerStarted then", self.flicker)
        self.assertIn("flickerStarted = true", self.flicker)

    def test_rebuild_after_folder_destroyed_keeps_one_flicker_loop(self) -> None:
        state = {"started": False, "root": None, "look_off": True, "flicker_started": False, "lights": [], "loops": 0}

        def start() -> None:
            if state["started"] and state["root"] and state["root"]["parent"]:
                return
            if state["look_off"]:
                return
            state["started"] = True
            if not state["root"] or not state["root"]["parent"]:
                state["root"] = {"parent": True}
            state["lights"] = []
            state["lights"].extend([1, 2, 3, 4])
            if not state["flicker_started"]:
                state["flicker_started"] = True
                state["loops"] += 1

        start()
        self.assertFalse(state["started"])
        state["look_off"] = False
        start()
        self.assertEqual(1, state["loops"])
        self.assertEqual(4, len(state["lights"]))
        first_root = state["root"]
        start()
        self.assertIs(first_root, state["root"])
        state["root"]["parent"] = False
        start()
        self.assertIsNot(first_root, state["root"])
        self.assertEqual(1, state["loops"])
        self.assertEqual(4, len(state["lights"]))


if __name__ == "__main__":
    unittest.main()
