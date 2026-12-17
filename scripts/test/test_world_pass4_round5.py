"""World pass 4 round 5: BETA FallSave.start must not bind duplicate loops."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "FallSave.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "FallSave.luau"


class FallSaveStartTest(unittest.TestCase):
    def test_beta_start_has_once_guard_before_spawn_cleanup(self) -> None:
        src = BETA.read_text(encoding="utf-8")
        self.assertTrue("local started = false" in src, "beta FallSave needs started flag")
        start = src.index("function FallSave.start()")
        block = src[start:]
        self.assertTrue("if started then" in block, "beta start needs early return guard")
        self.assertTrue("started = true" in block, "beta start must set started")
        self.assertLess(block.index("if started then"), block.index("started = true"), "guard must precede set")
        self.assertLess(block.index("started = true"), block.index("fixStraySpawns()"), "set must precede spawn cleanup")

    def test_spawn_cleanup_and_heartbeat_stay(self) -> None:
        for path in (BETA, MAP):
            src = path.read_text(encoding="utf-8")
            self.assertTrue("d.Position.Y < -60" in src, f"{path.name} stray spawn guard stays")
            self.assertTrue("RunService.Heartbeat:Connect(step)" in src, f"{path.name} heartbeat stays")


if __name__ == "__main__":
    unittest.main()
