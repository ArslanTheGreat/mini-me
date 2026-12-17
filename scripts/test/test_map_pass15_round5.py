"""Pass 15 round 5: Board.start sets started before replacing the remote and wiring, so a throw locks retry."""

from __future__ import annotations

import math
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server/Hoverboard.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass15Round5(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.start = self.raw[self.raw.index("function Board.start()"):]

    def test_started_set_after_wiring(self) -> None:
        start = self.start
        self.assertIn("started = true", start)
        old = start.index('ReplicatedStorage:FindFirstChild("HGBoard")')
        self.assertIn("if started then\n\t\treturn\n\tend", start)
        self.assertLess(start.index("if started then"), old)
        self.assertLess(old, start.index("started = true"))
        self.assertLess(start.index("Players.PlayerRemoving:Connect"), start.index("started = true"))

    def test_second_start_still_returns_early(self) -> None:
        start = self.start
        self.assertIn("if started then\n\t\treturn\n\tend", start)
        self.assertIn("started = true", start)
        self.assertLess(start.index('ReplicatedStorage:FindFirstChild("HGBoard")'), start.index("started = true"))

    def test_failed_wiring_leaves_guard_open_for_retry(self) -> None:
        self.assertLess(self.start.index('ReplicatedStorage:FindFirstChild("HGBoard")'), self.start.index("started = true"))
        started = False
        wired, remotes = 0, 0

        def start(fail: bool = False):
            nonlocal started, wired, remotes
            if started:
                return None
            remotes += 1
            if fail:
                raise RuntimeError("throw while connecting")
            wired += 1
            started = True
            return "wired"

        with self.assertRaises(RuntimeError):
            start(True)
        self.assertFalse(started)
        self.assertEqual("wired", start(False))
        self.assertIsNone(start(False))
        self.assertEqual((1, 2), (wired, remotes))


if __name__ == "__main__":
    unittest.main()
