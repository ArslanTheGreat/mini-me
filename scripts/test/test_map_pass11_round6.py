"""Pass 11 round 7: TownFolk.start guards the live folder instead of rebuilding it."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "TownFolk.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass11Round7(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.start = self.raw[self.raw.index("function TownFolk.start()"):]

    def test_start_guard_checks_the_live_folder(self) -> None:
        self.assertIn("local started = false", self.raw)
        self.assertIn("local builtFolder = nil", self.raw)
        self.assertIn("if started and builtFolder and builtFolder.Parent then", self.start)
        self.assertIn("return builtFolder", self.start)
        self.assertLess(
            self.start.index("if started and builtFolder and builtFolder.Parent then"),
            self.start.index("holder:Destroy()"),
        )

    def test_live_folder_is_recorded_before_the_build_finishes(self) -> None:
        self.assertIn("builtFolder = holder", self.start)
        self.assertLess(self.start.index("builtFolder = holder"), self.start.index("cacheDoors()"))
        self.assertLess(self.start.index("cacheDoors()"), self.start.index("People.build(cfg)"))
        self.assertIn("started = true", self.start)
        self.assertLess(self.start.index("started = true"), self.start.index("holder:Destroy()"))

    def test_second_start_simulation_keeps_the_same_folder(self) -> None:
        self.assertIn("builtFolder.Parent", self.start)
        state = {"started": False, "built": None, "builds": 0, "destroys": 0}

        def start():
            if state["started"] and state["built"] and state["built"]["parent"]:
                return state["built"]
            state["started"] = True
            if state["built"] and state["built"]["parent"]:
                state["destroys"] += 1
            state["built"] = {"parent": True, "people": 9}
            state["builds"] += 1
            return state["built"]

        first = start()
        second = start()
        self.assertIs(first, second)
        self.assertEqual(1, state["builds"])
        self.assertEqual(0, state["destroys"])

        state["built"]["parent"] = False
        third = start()
        self.assertIsNot(first, third)
        self.assertEqual(2, state["builds"])
        self.assertEqual(0, state["destroys"])


if __name__ == "__main__":
    unittest.main()
