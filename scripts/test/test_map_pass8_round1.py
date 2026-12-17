"""Pass 8 round 1: Save retry clears the player's retry save state on success."""

from __future__ import annotations

import pathlib
import subprocess
import tempfile
import unittest

from scripts.test import test_map_pass4_round9 as base

ROOT = pathlib.Path(__file__).resolve().parents[2]
SAVE = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "Save.luau"

SPEC_STATE = r"""
FAIL_NEXT = 1
want(Save.save(player) == false, "first save is refused and queued")
want(player:GetAttribute("HG_SaveState") == "retry", "state is retry after a refused save, got " .. tostring(player:GetAttribute("HG_SaveState")))
local co = WAITING[1]
local ok, why = coroutine.resume(co)
want(ok, "retry worker resume ok: " .. tostring(why))
want(DATA["Player_101"].wallet.shards == 450, "retry wrote 450")
want(player:GetAttribute("HG_SaveState") == "ready", "state is ready after a successful retry, got " .. tostring(player:GetAttribute("HG_SaveState")))
print("PASS8 R1 STATE OK")
"""

SPEC_RETRY_FAIL_THEN_OK = r"""
FAIL_NEXT = 1
want(Save.save(player) == false, "first save is refused and queued")
want(player:GetAttribute("HG_SaveState") == "retry", "state is retry after a refused save")
local co = WAITING[1]
FAIL_NEXT = 1
local ok, why = coroutine.resume(co)
want(ok, "retry worker resume ok: " .. tostring(why))
want(player:GetAttribute("HG_SaveState") == "retry", "a failed retry keeps the retry state, got " .. tostring(player:GetAttribute("HG_SaveState")))
local ok2, why2 = coroutine.resume(co)
want(ok2, "second retry resume ok: " .. tostring(why2))
want(DATA["Player_101"].wallet.shards == 450, "second retry wrote 450")
want(player:GetAttribute("HG_SaveState") == "ready", "state is ready after the retry that succeeds, got " .. tostring(player:GetAttribute("HG_SaveState")))
print("PASS8 R1 RETRY OK")
"""


SPEC_READY = r"""
FAIL_NEXT = 1
local refused = Save.save(player)
want(refused == false, "first save is refused and queued")
local co = WAITING[1]
local ok, why = coroutine.resume(co)
want(ok, "retry worker resume ok: " .. tostring(why))
want(DATA["Player_101"].wallet.shards == 450, "retry wrote 450, got " .. tostring(DATA["Player_101"] and DATA["Player_101"].wallet.shards))
want(player:GetAttribute("HG_SaveState") == "ready", "retry leaves save state ready, got " .. tostring(player:GetAttribute("HG_SaveState")))
print("PASS8 R1 READY OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass8Round1(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SAVE.read_text(encoding="utf-8")

    def test_retry_clears_the_matching_players_save_state(self) -> None:
        retry = self.raw[self.raw.index("local function retryPending"):self.raw.index("-- Serialize writers.")]
        self.assertIn("for player, session in pairs(sessions) do", retry)
        self.assertIn('player:SetAttribute("HG_SaveState", "ready")', retry)
        self.assertLess(retry.index("session.profile.saveRevision = revision"), retry.index('player:SetAttribute("HG_SaveState", "ready")'))
        self.assertLess(retry.index('player:SetAttribute("HG_SaveState", "ready")'), retry.index('return true, "ok"'))

    def run_headless(self, spec: str, marker: str) -> None:
        binary = base.luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = base.SETUP.replace("__SAVE_SOURCE__", self.raw) + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "save81.spec.luau"
            path.write_text(base.SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_successful_retry_clears_retry_state(self) -> None:
        self.run_headless(SPEC_STATE, "PASS8 R1 STATE OK")

    def test_failed_retry_keeps_state_until_a_retry_succeeds(self) -> None:
        self.run_headless(SPEC_RETRY_FAIL_THEN_OK, "PASS8 R1 RETRY OK")


    def test_retry_sets_the_live_session_player_to_ready(self) -> None:
        retry = self.raw[self.raw.index("local function retryPending"):self.raw.index("-- Serialize writers.")]
        self.assertIn('session.player:SetAttribute("HG_SaveState", "ready")', retry)
        self.assertIn("if session.player then", retry)
        self.assertLess(retry.index("session.expected = revision"), retry.index('session.player:SetAttribute("HG_SaveState", "ready")'))
        self.assertLess(retry.index('session.player:SetAttribute("HG_SaveState", "ready")'), retry.index('return true, "ok"'))

    def test_session_keeps_a_reference_to_its_player(self) -> None:
        load = self.raw[self.raw.index("function Save.load"):self.raw.index("Save.profile = Save.load")]
        self.assertIn("key = Config.save.keyPrefix .. player.UserId, player = player", load)
        self.assertIn("player:SetAttribute(\"HG_SaveState\", state)", load)

    def run_headless(self, spec: str, marker: str) -> None:
        binary = base.luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = base.SETUP.replace("__SAVE_SOURCE__", self.raw) + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "save81.spec.luau"
            path.write_text(base.SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_successful_retry_puts_save_state_back_to_ready(self) -> None:
        self.run_headless(SPEC_READY, "PASS8 R1 READY OK")


if __name__ == "__main__":
    unittest.main()
