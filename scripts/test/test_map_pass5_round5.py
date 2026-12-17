"""Pass 5 round 5: verify the already-landed Landing start wiring on server and client."""

from __future__ import annotations

import pathlib
import shutil
import subprocess
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
CAVERN = SRC / "server" / "VillageCavern.luau"
LINK = SRC / "client" / "BetaClientLink.luau"


def luau_binary() -> str | None:
    for candidate in (ROOT / ".tools" / "luau", ROOT / ".tools" / "dl" / "luau" / "luau"):
        if candidate.is_file():
            return str(candidate)
    return shutil.which("luau") or shutil.which("luau.exe")


def server_block() -> str:
    raw = CAVERN.read_text(encoding="utf-8")
    start = raw.index("if not landingHooked then")
    stop = raw.index("\tapplyPalette()", start)
    return raw[start:stop].rstrip()


def client_block() -> str:
    raw = LINK.read_text(encoding="utf-8")
    marker = raw.index("-- Pass 5 round 5: the Landing health flash starts")
    start = raw.index("task.spawn(function()", marker)
    stop = raw.index('\nreturn "BetaClientLink ready"', start)
    return raw[start:stop].rstrip()


def run_luau(spec: str) -> tuple[int, str]:
    binary = luau_binary()
    if not binary:
        raise unittest.SkipTest("no luau binary: run bash scripts/setup_tools.sh luau")
    with tempfile.TemporaryDirectory() as folder:
        path = pathlib.Path(folder) / "spec.luau"
        path.write_text(spec, encoding="utf-8")
        run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
    return run.returncode, (run.stdout + run.stderr).strip()


SERVER_SPEC = r"""
local existing = { { Name = "Existing1" }, { Name = "Existing2" } }
local started = {}
local handlers = {}
Players = {
  GetPlayers = function() return existing end,
  PlayerAdded = {
    Connect = function(_, fn) table.insert(handlers, fn); return { Disconnect = function() end } end,
  },
}
local LandingMod = {
  start = function(player)
    assert(type(player) == "table" and player.Name, "Landing.start needs a player")
    table.insert(started, player.Name)
    return { watch = player.Name }
  end,
}
Shared = {
  WaitForChild = function(_, name)
    assert(name == "Landing", "expected Landing, got " .. tostring(name))
    return LandingMod
  end,
}
require = function(mod) return mod end
task = { spawn = function(fn) fn() end }
local warnings = {}
warn = function(message) table.insert(warnings, message) end
landingHooked = false
__BLOCK__
assert(#started == 2, "every present player starts once, got " .. tostring(#started))
assert(started[1] == "Existing1" and started[2] == "Existing2", "both present players start")
assert(#handlers == 1, "one PlayerAdded hook, got " .. tostring(#handlers))
handlers[1]({ Name = "Joiner" })
assert(#started == 3 and started[3] == "Joiner", "a joining player starts once")
__BLOCK__
assert(#started == 3, "a second boot must not start players again")
assert(#handlers == 1, "a second boot must not add another hook")
assert(#warnings == 0, "no warnings expected")
print("PASS5 R5 SERVER OK")
"""

CLIENT_SPEC = r"""
local attrs = {}
local called = {}
local localPlayer = {
  Name = "Me",
  SetAttribute = function(_, k, v) attrs[k] = v end,
}
local FAIL = __FAIL__
local LandingMod = {
  client = function(player)
    assert(player == localPlayer, "Landing.client must run for the local player")
    if FAIL then error("landing flash boom") end
    table.insert(called, player)
    return true
  end,
}
ReplicatedStorage = {
  WaitForChild = function(_, name)
    if name == "Shared" then
      return {
        WaitForChild = function(_, inner)
          assert(inner == "Landing", "expected Landing, got " .. tostring(inner))
          return LandingMod
        end,
      }
    end
    error("expected Shared, got " .. tostring(name))
  end,
}
game = {
  GetService = function(_, name)
    assert(name == "Players", name)
    return { LocalPlayer = localPlayer }
  end,
}
require = function(mod) return mod end
task = { spawn = function(fn) fn() end }
__BLOCK__
if FAIL then
  assert(#called == 0, "failed client start must not count as called")
  assert(attrs.HG_LandingErr ~= nil, "client start error is recorded on the player")
  print("PASS5 R5 CLIENT ERROR OK")
else
  assert(#called == 1 and called[1] == localPlayer, "Landing.client runs once for the local player")
  assert(attrs.HG_LandingErr == nil, "no error expected")
  print("PASS5 R5 CLIENT OK")
end
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass5Round5(unittest.TestCase):
    def test_friend_wiring_is_present_guarded_and_single_call_per_side(self) -> None:
        cavern = CAVERN.read_text(encoding="utf-8")
        link = LINK.read_text(encoding="utf-8")
        start = cavern[cavern.index("function Cavern.start()"):]
        self.assertIn("local landingHooked = false", cavern)
        self.assertIn('require(Shared:WaitForChild("Landing"))', start)
        self.assertIn("landingHooked = true", start)
        self.assertIn("Landing.start(player)", start)
        self.assertIn("Players.PlayerAdded:Connect(watchLanding)", start)
        self.assertIn("for _, player in ipairs(Players:GetPlayers()) do", start)
        self.assertIn("task.spawn(function()", start)
        self.assertIn('Shared"):WaitForChild("Landing"))', link)
        self.assertIn('Landing.client(game:GetService("Players").LocalPlayer)', link)
        self.assertIn("HG_LandingErr", link)
        self.assertIn("task.spawn(function()", link)
        self.assertLess(link.index("task.spawn(function()"), link.index("Landing.client("))
        self.assertIn('return "BetaClientLink ready"', link)

    def test_server_landing_starts_for_present_and_joining_players_once(self) -> None:
        spec = SERVER_SPEC.replace("__BLOCK__", server_block())
        status, out = run_luau(spec)
        self.assertEqual(0, status, out)
        self.assertIn("PASS5 R5 SERVER OK", out)

    def test_client_landing_runs_once_for_local_player_and_records_failure(self) -> None:
        block = client_block()
        ok_spec = CLIENT_SPEC.replace("__BLOCK__", block).replace("__FAIL__", "false")
        status, out = run_luau(ok_spec)
        self.assertEqual(0, status, out)
        self.assertIn("PASS5 R5 CLIENT OK", out)
        fail_spec = CLIENT_SPEC.replace("__BLOCK__", block).replace("__FAIL__", "true")
        status, out = run_luau(fail_spec)
        self.assertEqual(0, status, out)
        self.assertIn("PASS5 R5 CLIENT ERROR OK", out)


if __name__ == "__main__":
    unittest.main()
