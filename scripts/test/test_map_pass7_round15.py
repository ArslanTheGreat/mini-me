"""Pass 7 round 15: Save retry updates the live session's expected revision."""

from __future__ import annotations

import pathlib
import subprocess
import tempfile
import unittest

from scripts.test import test_map_pass4_round9 as base

ROOT = pathlib.Path(__file__).resolve().parents[2]
SAVE = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "Save.luau"

SPEC_RETRY = r"""
FAIL_NEXT = 1
local refused = Save.save(player)
want(refused == false, "first save is refused and queued")
want(#WAITING >= 1, "retry worker is waiting")
local co = WAITING[1]
local ok, why = coroutine.resume(co)
want(ok, "retry worker resume ok: " .. tostring(why))
want(DATA["Player_101"].wallet.shards == 450, "retry wrote 450, got " .. tostring(DATA["Player_101"] and DATA["Player_101"].wallet.shards))
want(DATA["Player_101"].saveRevision ~= "rev-1", "retry wrote a fresh revision")
want(player:GetAttribute("HG_SaveState") ~= "conflict", "retry must not leave a conflict state, got " .. tostring(player:GetAttribute("HG_SaveState")))
profile.wallet.shards = 440
local again = Save.save(player)
want(again == true, "next save after the retry succeeds instead of a false conflict")
want(DATA["Player_101"].wallet.shards == 440, "next save wrote 440, got " .. tostring(DATA["Player_101"].wallet.shards))
want(player:GetAttribute("HG_SaveState") == "ready", "save state is ready after the next save")
print("PASS7 R15 RETRY OK")
"""

SPEC_FAILED_RETRY = r"""
FAIL_NEXT = 1
want(Save.save(player) == false, "first save is refused and queued")
FAIL_NEXT = 1
local co = WAITING[1]
local ok, why = coroutine.resume(co)
want(ok, "retry worker resume ok: " .. tostring(why))
want(DATA["Player_101"].wallet.shards == 500, "failed retry leaves the old saved balance")
FAIL_NEXT = 0
profile.wallet.shards = 445
local again = Save.save(player)
want(again == true, "session stays writable after a failed retry")
want(DATA["Player_101"].wallet.shards == 445, "save after failed retry wrote 445, got " .. tostring(DATA["Player_101"].wallet.shards))
print("PASS7 R15 FAILED RETRY OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass7Round15(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SAVE.read_text(encoding="utf-8")

    def test_retry_syncs_the_session_expected_revision(self) -> None:
        retry = self.raw[self.raw.index("local function retryPending"):self.raw.index("-- Serialize writers.")]
        self.assertIn("local revision = result.saveRevision", retry)
        self.assertIn("for player, session in pairs(sessions) do", retry)
        self.assertIn("if session.key == key then", retry)
        self.assertIn("session.expected = revision", retry)
        self.assertIn("session.profile.saveRevision = revision", retry)
        self.assertLess(retry.index("session.expected = revision"), retry.index('return true, "ok"'))

    def run_headless(self, spec: str, marker: str) -> None:
        binary = base.luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = base.SETUP.replace("__SAVE_SOURCE__", self.raw) + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "save715.spec.luau"
            path.write_text(base.SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_retry_then_save_succeeds_without_conflict(self) -> None:
        self.run_headless(SPEC_RETRY, "PASS7 R15 RETRY OK")

    def test_failed_retry_keeps_the_session_writable(self) -> None:
        self.run_headless(SPEC_FAILED_RETRY, "PASS7 R15 FAILED RETRY OK")


if __name__ == "__main__":
    unittest.main()
