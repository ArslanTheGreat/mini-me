"""Pass 8 round 8: NpcTalk.start has a started guard so a second call cannot stack prompt handlers."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "NpcTalk.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass8Round8(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.start = self.raw[self.raw.index("function NpcTalk.start()"):]

    def test_start_declares_a_started_guard_before_the_scan(self) -> None:
        self.assertIn("local started = false", self.raw)
        self.assertLess(self.raw.index("local started = false"), self.raw.index("function NpcTalk.start()"))
        guard = self.start.index("if started then")
        self.assertLess(guard, self.start.index("local remote = ReplicatedStorage:FindFirstChild(NpcTalk.REMOTE)"))
        self.assertLess(guard, self.start.index("workspace:GetDescendants()"))

    def test_second_start_returns_the_cached_prompt_count(self) -> None:
        self.assertIn("if started then\n\t\treturn NpcTalk.dressed or 0\n\tend", self.start)
        self.assertGreater(self.start.index("started = true"), self.start.index("local remote = ReplicatedStorage:FindFirstChild(NpcTalk.REMOTE)"))
        self.assertIn("NpcTalk.dressed = dressed", self.start)

    def test_prompt_triggered_is_wired_only_inside_the_guarded_start(self) -> None:
        self.assertEqual(1, self.raw.count("prompt.Triggered:Connect("))
        self.assertIn("started = true", self.start)
        self.assertEqual(1, self.raw.count("function NpcTalk.start()"))


if __name__ == "__main__":
    unittest.main()
