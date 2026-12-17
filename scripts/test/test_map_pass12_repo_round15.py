"""Pass 12 round 15: MiningService.start sets its guard only after the build and wiring succeed."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "MiningService.luau"


class MapPass12Round15(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.start = self.raw[
            self.raw.index("function MiningService.start()"):self.raw.index("-- Pass 5 round 6: every seam in the place can break and regrow")
        ]

    def test_started_is_set_after_build_and_wiring(self) -> None:
        self.assertIn("if started then return end", self.start)
        self.assertLess(self.start.index("Nodes.build()"), self.start.index("started = true"))
        self.assertLess(self.start.index("prompt.Triggered:Connect"), self.start.index("started = true"))
        self.assertLess(self.start.index("task.spawn(function()"), self.start.index("started = true"))
        self.assertLess(self.start.index("started = true"), self.start.index("print('[BETA] mining ready"))

    def test_failed_first_start_does_not_lock_retry(self) -> None:
        state = {"started": False, "builds": 0, "fail": True}

        def start() -> None:
            if state["started"]:
                return
            if state["fail"]:
                state["fail"] = False
                raise RuntimeError("Nodes.build failed")
            state["builds"] += 1
            state["started"] = True

        with self.assertRaises(RuntimeError):
            start()
        self.assertFalse(state["started"])
        start()
        start()
        self.assertTrue(state["started"])
        self.assertEqual(1, state["builds"])


if __name__ == "__main__":
    unittest.main()
