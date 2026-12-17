"""Pass 9 round 1: Save sets the conflict state on a retry or shutdown conflict."""

from __future__ import annotations

import pathlib
import subprocess
import tempfile
import unittest

from scripts.test import test_map_pass4_round9 as base

ROOT = pathlib.Path(__file__).resolve().parents[2]
SAVE = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "Save.luau"

SPEC_RETRY_CONFLICT = r"""
FAIL_NEXT = 1
want(Save.save(player) == false, "first save is refused and queued")
DATA["Player_101"].saveRevision = "rev-other"
DATA["Player_101"].wallet.shards = 900
local co = WAITING[1]
local ok, why = coroutine.resume(co)
want(ok, "retry worker resume ok: " .. tostring(why))
want(DATA["Player_101"].wallet.shards == 900, "the newer stored profile is kept")
want(player:GetAttribute("HG_SaveState") == "conflict", "retry conflict sets HG_SaveState conflict, got " .. tostring(player:GetAttribute("HG_SaveState")))
local calls = UPDATE_CALLS
want(Save.save(player) == false, "the conflicted session stays unwritable")
want(UPDATE_CALLS == calls, "no write is tried after a conflict")
print("PASS9 R1 RETRY CONFLICT OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass9Round1(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SAVE.read_text(encoding="utf-8")
        self.worker = self.raw[self.raw.index("task.spawn(function()\n\twhile true do\n\t\ttask.wait(5)"):self.raw.index("function Save.leave(player)")]
        self.flush = self.raw[self.raw.index("function Save.flush()"):self.raw.index("function Save.push(player)")]

    def test_mark_conflict_helper_clears_the_session_and_sets_the_attribute(self) -> None:
        self.assertIn("local function markConflict(key, who)", self.raw)
        helper = self.raw[self.raw.index("local function markConflict(key, who)"):self.raw.index("-- The retry worker.")]
        self.assertIn("for player, session in pairs(sessions) do", helper)
        self.assertIn("if session.key == key then", helper)
        self.assertIn("session.writable = false", helper)
        self.assertIn('player:SetAttribute("HG_SaveState", "conflict")', helper)
        self.assertLess(self.raw.index("local function markConflict(key, who)"), self.raw.index("-- The retry worker."))

    def test_retry_worker_and_shutdown_flush_mark_conflict_before_publishing(self) -> None:
        worker_conflict = self.worker[self.worker.index('elseif why == "newer profile" then'):]
        self.assertIn("markConflict(key, entry.player)", worker_conflict)
        self.assertLess(worker_conflict.index("markConflict(key, entry.player)"), worker_conflict.index('publish("conflict")'))
        flush_conflict = self.flush[self.flush.index('elseif why == "newer profile" then'):]
        self.assertIn("markConflict(key, entry.player)", flush_conflict)
        self.assertLess(flush_conflict.index("markConflict(key, entry.player)"), flush_conflict.index('publish("conflict")'))

    def run_headless(self, spec: str, marker: str) -> None:
        binary = base.luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = base.SETUP.replace("__SAVE_SOURCE__", self.raw) + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "save91.spec.luau"
            path.write_text(base.SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_retry_conflict_marks_the_player_and_stops_writes(self) -> None:
        self.run_headless(SPEC_RETRY_CONFLICT, "PASS9 R1 RETRY CONFLICT OK")


if __name__ == "__main__":
    unittest.main()
