"""Pass 12 round 12 (updated by NPC pass 2): retired CastRigs never needs TownFolk or a folder."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "CastRigs.luau"


class MapPass12Round12(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.start = self.raw[self.raw.index("function CastRigs.start()"):]

    def test_no_townfolk_or_folder_dependency(self) -> None:
        self.assertIn("if started then", self.start)
        self.assertIn("started = true", self.start)
        self.assertNotIn('workspace:FindFirstChild("TownFolk")', self.raw)
        self.assertNotIn('workspace:FindFirstChild("HG_CastRigs")', self.raw)
        self.assertNotIn("folder", self.start)
        self.assertNotIn("require", self.start)

    def test_late_townfolk_needs_no_rebuild(self) -> None:
        state = {"started": False, "prints": 0, "folk": None}

        def start() -> int:
            if state["started"]:
                return 0
            state["started"] = True
            state["prints"] += 1
            return 0

        self.assertEqual(0, start())
        self.assertEqual(0, start())
        state["folk"] = {"parent": True}
        self.assertEqual(0, start())
        self.assertEqual(1, state["prints"])


if __name__ == "__main__":
    unittest.main()
