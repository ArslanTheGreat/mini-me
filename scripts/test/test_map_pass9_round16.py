"""Pass 9 round 16: DeepWell.start ignores a second start."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "DeepWell.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass9Round16(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.start = self.raw[self.raw.index("function DeepWell.start()"):]

    def test_start_has_a_guard_before_the_control_and_remotes(self) -> None:
        self.assertIn("local started = false", self.raw)
        self.assertIn("if started then\n\t\treturn\n\tend\n\tstarted = true", self.start)
        self.assertLess(self.start.index("if started then"), self.start.index('game:GetService("ServerStorage"):FindFirstChild("DeepWellControl")'))
        self.assertLess(self.start.index("started = true"), self.start.index("DeepWellRemotes"))
        self.assertLess(self.raw.index("local started = false"), self.raw.index("function DeepWell.start()"))

    def test_start_still_wires_remotes_and_players(self) -> None:
        self.assertIn('local remotes = ReplicatedStorage:FindFirstChild("DeepWellRemotes")', self.start)
        self.assertIn('getState.Name = "GetState"', self.start)
        self.assertIn("Players.PlayerAdded:Connect(function(player)", self.start)
        self.assertIn("for _, player in ipairs(Players:GetPlayers()) do", self.start)

    def test_guard_does_not_destroy_the_old_remotes(self) -> None:
        guard = self.start[self.start.index("if started then"):self.start.index("started = true")]
        self.assertIn("return", guard)
        self.assertNotIn("Destroy()", guard)
        self.assertEqual(1, self.start.count("remotes.Name = \"DeepWellRemotes\""))


if __name__ == "__main__":
    unittest.main()
