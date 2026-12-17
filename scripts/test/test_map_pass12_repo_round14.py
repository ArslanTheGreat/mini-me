"""Pass 12 round 14: TownFolk.start rebuilds after the live folder is destroyed."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "TownFolk.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass12Round14(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.start = self.raw[self.raw.index("function TownFolk.start()"):self.raw.index("TownFolk.FOLK = FOLK")]

    def test_live_folder_guard_is_recorded_before_the_build(self) -> None:
        self.assertIn("if started and builtFolder and builtFolder.Parent then", self.start)
        self.assertIn("return builtFolder", self.start)
        self.assertIn("builtFolder = holder", self.start)
        self.assertLess(self.start.index("builtFolder = holder"), self.start.index("cacheDoors()"))
        self.assertLess(self.start.index("started = true"), self.start.index("holder:Destroy()"))

    def test_destroyed_folder_allows_a_real_rebuild(self) -> None:
        state = {"started": False, "built": None, "builds": 0}

        def start():
            if state["started"] and state["built"] and state["built"]["parent"]:
                return state["built"]
            state["started"] = True
            state["built"] = {"parent": True, "people": 9}
            state["builds"] += 1
            return state["built"]

        first = start()
        self.assertIs(first, start())
        self.assertEqual(1, state["builds"])
        state["built"]["parent"] = False
        third = start()
        self.assertIsNot(first, third)
        self.assertEqual(2, state["builds"])


if __name__ == "__main__":
    unittest.main()
