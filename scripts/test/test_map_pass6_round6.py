"""Pass 6 round 6: failed save load does not publish a zeroed profile."""

from __future__ import annotations

import pathlib
import subprocess
import tempfile
import unittest

from scripts.test import test_map_pass4_round9 as base

ROOT = pathlib.Path(__file__).resolve().parents[2]
SAVE = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "Save.luau"

FAIL_SETUP = r"""
local Save = (function()
__SAVE_SOURCE__
end)()
DATA["Player_101"] = {
  wallet = { shards = 500, glimmer = 20, lumen = 3 },
  cores = {},
  pick = 1,
  saveRevision = "rev-1",
}
local player = newPlayer("Tester", 101)
FAIL_NEXT = 1
local profile = Save.load(player)
want(profile ~= nil, "failed load still returns a safe internal profile")
"""

FAIL_SPEC = r"""
want(player:GetAttribute("HG_SaveState") == "unavailable", "failed load marks save unavailable, got " .. tostring(player:GetAttribute("HG_SaveState")))
want(player:GetAttribute("BETA_Shards") == nil, "failed load does not publish zero Shards, got " .. tostring(player:GetAttribute("BETA_Shards")))
want(player:GetAttribute("BETA_Cores") == nil, "failed load does not publish zero cores")
want(player:GetAttribute("BETA_Pick") == nil, "failed load does not publish pick tier 1")
local toast = tostring(player:GetAttribute("BETA_Toast") or "")
want(string.find(toast, "Save unavailable", 1, true) ~= nil, "failed load shows the unavailable message, got " .. toast)
want(Save.save(player) == false, "failed session cannot write")
profile.wallet.shards = 999
Save.push(player)
want(player:GetAttribute("BETA_Shards") == nil, "Save.push after failed load still does not publish zeros")
print("PASS6 R6 FAIL OK")
"""

OK_SETUP = r"""
local Save = (function()
__SAVE_SOURCE__
end)()
DATA["Player_101"] = {
  wallet = { shards = 500, glimmer = 20, lumen = 3 },
  cores = {},
  pick = 2,
  saveRevision = "rev-1",
}
local player = newPlayer("Tester", 101)
local profile = Save.load(player)
want(profile ~= nil, "profile loads")
want(profile.wallet.shards == 500, "saved balance loads")
"""

OK_SPEC = r"""
want(player:GetAttribute("HG_SaveState") == "ready", "good load marks ready")
want(player:GetAttribute("BETA_Shards") == 500, "good load publishes saved Shards, got " .. tostring(player:GetAttribute("BETA_Shards")))
want(player:GetAttribute("BETA_Pick") == 2, "good load publishes saved pick tier, got " .. tostring(player:GetAttribute("BETA_Pick")))
want(player:GetAttribute("BETA_Toast") == nil, "good load shows no failure toast")
Save.push(player)
want(player:GetAttribute("BETA_Shards") == 500, "Save.push keeps the saved balance")
print("PASS6 R6 OK OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass6Round6(unittest.TestCase):
    def setUp(self) -> None:
        self.src = SAVE.read_text(encoding="utf-8")

    def test_failed_load_is_marked_and_not_pushed_as_zero(self) -> None:
        for phrase in (
            "s.loadFailed = true",
            "if s.loadFailed then",
            'Save.toast(player, "Save unavailable: progress will not be saved this session")',
            "if s and s.loadFailed then",
            "if ok then",
        ):
            self.assertIn(phrase, self.src, phrase)
        load = self.src[self.src.index("function Save.load"):self.src.index("Save.profile = Save.load")]
        self.assertLess(load.index("s.loadFailed = true"), load.index("player:SetAttribute(\"HG_SaveState\", state)"))
        self.assertLess(load.index("if s.loadFailed then"), load.index("pushProfile(player, s.profile)"))
        push = self.src[self.src.index("function Save.push(player)"):self.src.index("function Save.toast(player, text)")]
        self.assertIn("if s and s.loadFailed then\n\t\treturn\n\tend", push)

    def run_spec(self, setup: str, spec: str, marker: str) -> None:
        binary = base.luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = setup.replace("__SAVE_SOURCE__", self.src) + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "save6.spec.luau"
            path.write_text(base.SHIM + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_failed_datastore_load_keeps_zeros_off_the_player(self) -> None:
        self.run_spec(FAIL_SETUP, FAIL_SPEC, "PASS6 R6 FAIL OK")

    def test_good_datastore_load_still_publishes_the_saved_profile(self) -> None:
        self.run_spec(OK_SETUP, OK_SPEC, "PASS6 R6 OK OK")


if __name__ == "__main__":
    unittest.main()
