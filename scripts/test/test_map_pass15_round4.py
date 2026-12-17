"""Pass 15 round 4: SeamFloor.start sets started before the rebuild, so a throw during the build locks retry."""

from __future__ import annotations

import math
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server/SeamFloor.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass15Round4(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.start = self.raw[self.raw.index("function SeamFloor.start("):]
        self.start = self.start[: self.start.index("\nend\n") + 5]

    def test_started_set_after_rebuild(self) -> None:
        start = self.start
        self.assertIn("started = true", start)
        old = start.index('workspace:FindFirstChild("HG_SeamFloor")')
        self.assertIn("if started then\n\t\treturn\n\tend", start)
        self.assertLess(start.index("if started then"), old)
        self.assertLess(old, start.index("started = true"))
        self.assertLess(start.index('print(string.format("[Seam] floor at'), start.index("started = true"))

    def test_second_start_and_no_seam(self) -> None:
        start = self.start
        self.assertIn("started = true", start)
        self.assertLess(start.index("if not seam then"), start.index("started = true"))
        self.assertLess(start.index('workspace:FindFirstChild("HG_SeamFloor")'), start.index("started = true"))

    def test_failed_build_leaves_guard_open_for_retry(self) -> None:
        self.assertLess(self.start.index('workspace:FindFirstChild("HG_SeamFloor")'), self.start.index("started = true"))
        state = {"started": False, "builds": 0, "destroyed": 0}

        def start(has_seam: bool = True, fail: bool = False, has_old: bool = False):
            if state["started"]:
                return None
            if not has_seam:
                return False
            if has_old:
                state["destroyed"] += 1
                if fail:
                    raise RuntimeError("throw during build")
            state["builds"] += 1
            state["started"] = True
            return True

        with self.assertRaises(RuntimeError):
            start(True, True, True)
        self.assertFalse(state["started"])
        self.assertFalse(start(False))
        self.assertTrue(start(True, False, False))
        self.assertIsNone(start(True, False, True))
        self.assertEqual((1, 1), (state["builds"], state["destroyed"]))


if __name__ == "__main__":
    unittest.main()
