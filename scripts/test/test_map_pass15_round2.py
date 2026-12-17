"""Pass 15 round 2: FloorPatch.start sets started before the rebuild, so a throw during the build locks retry."""

from __future__ import annotations

import math
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server/FloorPatch.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass15Round2(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.start = self.raw[self.raw.index("function FloorPatch.start("):]
        self.start = self.start[: self.start.index("\nend\n") + 5]

    def test_started_set_after_rebuild(self) -> None:
        start = self.start
        self.assertIn("started = true", start)
        old = start.index('workspace:FindFirstChild("HG_FloorPatch")')
        self.assertLess(start.index("if started then\n\t\treturn\n\tend"), old)
        self.assertLess(old, start.index("started = true"))
        self.assertLess(start.index("print(string.format"), start.index("started = true"))

    def test_second_start_still_returns_early(self) -> None:
        start = self.start
        self.assertIn("if started then\n\t\treturn\n\tend", start)
        self.assertIn("started = true", start)
        self.assertLess(start.index('workspace:FindFirstChild("HG_FloorPatch")'), start.index("started = true"))
        self.assertLess(start.index("print(string.format"), start.index("started = true"))

    def test_failed_build_leaves_guard_open_for_retry(self) -> None:
        self.assertLess(self.start.index('workspace:FindFirstChild("HG_FloorPatch")'), self.start.index("started = true"))
        started = False
        builds, destroyed = 0, 0

        def start(fail: bool = False, has_old: bool = False):
            nonlocal started, builds, destroyed
            if started:
                return None
            if has_old:
                destroyed += 1
                if fail:
                    raise RuntimeError("throw during build")
            builds += 1
            started = True
            return "built"

        with self.assertRaises(RuntimeError):
            start(True, True)
        self.assertFalse(started)
        self.assertEqual("built", start(False, False))
        self.assertIsNone(start(False, True))
        self.assertEqual((1, 1), (builds, destroyed))


if __name__ == "__main__":
    unittest.main()
