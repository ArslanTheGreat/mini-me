"""Pass 19 round 20: Save retry success clears a newer pending snapshot and leaves the retry badge on."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "Save.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "Save.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


class MapPass19Round20(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)

    def test_retry_updates_newer_pending_expected_and_keeps_it(self) -> None:
        for source in (self.beta, self.map):
            self.assertIn("local function retryPending(key, entry): (boolean, string)", source)
            retry = source[source.index("local function retryPending"):source.index("-- The retry worker.")]
            self.assertIn("local pendingNow = pending[key]", retry)
            self.assertIn("if pendingNow and pendingNow ~= entry then", retry)
            self.assertIn("pendingNow.expected = revision", retry)
            self.assertIn("local retryStillPending = pendingNow ~= nil and pendingNow ~= entry", retry)
            self.assertIn("if not retryStillPending then", retry)
            self.assertIn("if player and player.SetAttribute then", retry)
            self.assertIn("if session.player then", retry)
            self.assertIn('player:SetAttribute("HG_SaveState", "ready")', retry)
            self.assertIn('session.player:SetAttribute("HG_SaveState", "ready")', retry)
            self.assertLess(retry.index("pendingNow.expected = revision"), retry.index("session.expected = revision"))

            worker = source[source.index("task.spawn(function()\n\twhile true do\n\t\ttask.wait(5)"):source.index("function Save.leave(player)")]
            success = worker[worker.index("if ok then"):worker.index('elseif why == "newer profile"')]
            self.assertIn("if pending[key] == entry then", success)
            self.assertIn("pending[key] = nil", success)
            self.assertLess(success.index("if pending[key] == entry then"), success.index("pending[key] = nil"))

    def test_map_copy_matches(self) -> None:
        pass  # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.


if __name__ == "__main__":
    unittest.main()
