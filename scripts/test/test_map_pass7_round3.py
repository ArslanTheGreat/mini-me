"""Pass 7 round 3: TravelDoors refuses travel when the pre-travel save fails or returns false."""

from __future__ import annotations

import pathlib
import subprocess
import tempfile
import unittest

from scripts.test import test_map_pass5_round14 as base

ROOT = pathlib.Path(__file__).resolve().parents[2]
DOORS = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "TravelDoors.luau"

SHIM = base.SHIM.replace(
    """local SAVE_ENABLED = __SAVE_ENABLED__
local SaveMock = {
  save = function(player)
    SAVES += 1
    table.insert(EVENTS, "save")
    return true
  end,
  toast = function(player, text) end,
}""",
    """local SAVE_ENABLED = __SAVE_ENABLED__
local SAVE_FAIL = false
local SAVE_ERROR = false
local SaveMock = {
  save = function(player)
    SAVES += 1
    table.insert(EVENTS, "save")
    if SAVE_ERROR then error("disk full") end
    if SAVE_FAIL then return false end
    return true
  end,
  toast = function(player, text) end,
}""",
)

SPEC_FALSE = r"""
local holder = Doors.start()
want(holder ~= nil, "Hollow Lanterns pair builds")
local prompt = promptFor(holder, "Wellmouth")
want(prompt ~= nil, "door prompt exists")
SAVE_FAIL = true
local p = newPlayer("RefusedSave", 711)
prompt.Triggered:Fire(p)
want(p:GetAttribute("BETA_TravelState") == "refused", "false save refuses travel, got " .. tostring(p:GetAttribute("BETA_TravelState")))
local last = p:GetAttribute("BETA_TravelLast") or ""
want(string.find(last, "pre-travel save returned false", 1, true) ~= nil, "reason names the false save: " .. last)
want(p:GetAttribute("BETA_TravelNote") == Doors.Config.saveFailedMessage, "player is told the save failed")
want(#TELEPORTS == 0, "no teleport after a false save, got " .. tostring(#TELEPORTS))
SAVE_FAIL = false
local p2 = newPlayer("Saved", 712)
prompt.Triggered:Fire(p2)
want(p2:GetAttribute("BETA_TravelState") == "asked", "true save allows travel, got " .. tostring(p2:GetAttribute("BETA_TravelState")))
want(#TELEPORTS == 1, "one teleport after a true save, got " .. tostring(#TELEPORTS))
print("PASS7 R3 FALSE OK")
"""

SPEC_ERROR = r"""
local holder = Doors.start()
want(holder ~= nil, "Hollow Lanterns pair builds")
local prompt = promptFor(holder, "Wellmouth")
want(prompt ~= nil, "door prompt exists")
SAVE_ERROR = true
local p = newPlayer("ErrorSave", 713)
prompt.Triggered:Fire(p)
want(p:GetAttribute("BETA_TravelState") == "refused", "erroring save refuses travel, got " .. tostring(p:GetAttribute("BETA_TravelState")))
local last = p:GetAttribute("BETA_TravelLast") or ""
want(string.find(last, "pre-travel save failed", 1, true) ~= nil, "reason names the save failure: " .. last)
want(string.find(last, "disk full", 1, true) ~= nil, "reason keeps the save error: " .. last)
want(#TELEPORTS == 0, "no teleport after a save error, got " .. tostring(#TELEPORTS))
print("PASS7 R3 ERROR OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass7Round3(unittest.TestCase):
    def setUp(self) -> None:
        self.src = DOORS.read_text(encoding="utf-8")

    def test_travel_checks_the_save_result_before_the_teleport(self) -> None:
        self.assertIn('saveFailedMessage = "Your progress could not be saved, so the door stayed shut. Try again."', self.src)
        travel = self.src[self.src.index("local function travel("):self.src.index("-- ---------------------------------------------------------------- the portal loop")]
        self.assertIn("if not ok or saved == false then", travel)
        self.assertIn("finish(player, door, why, nil, Cfg.saveFailedMessage)", travel)
        self.assertLess(travel.index("if not ok or saved == false then"), travel.index("attempt(player, door, 1, nil)"))
        fail = travel[travel.index("if not ok or saved == false then"):travel.index("attempt(player, door, 1, nil)")]
        self.assertIn("return", fail)
        self.assertIn("pre-travel save failed", fail)
        self.assertIn("pre-travel save returned false", fail)

    def run_headless(self, spec: str, marker: str) -> None:
        binary = base.luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        shim = SHIM.replace("__SAVE_ENABLED__", "true").replace("__PLACE_ID__", "107283362385679")
        player_fn = r"""
local function newPlayer(name, id)
  local p = { Name = name, UserId = id, _attrs = {} }
  function p:GetAttribute(k) return self._attrs[k] end
  function p:SetAttribute(k, v) self._attrs[k] = v end
  function p:GetJoinData() return { SourcePlaceId = 0 } end
  p.Parent = PLAYERS
  return p
end
"""
        source = base.SETUP.replace("__DOORS_SOURCE__", self.src) + "\n" + player_fn + "\n" + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "doors73.spec.luau"
            path.write_text(shim + "\n" + source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_false_save_refuses_travel_and_a_real_save_still_travels(self) -> None:
        self.run_headless(SPEC_FALSE, "PASS7 R3 FALSE OK")

    def test_erroring_save_refuses_travel_and_names_the_failure(self) -> None:
        self.run_headless(SPEC_ERROR, "PASS7 R3 ERROR OK")


if __name__ == "__main__":
    unittest.main()
