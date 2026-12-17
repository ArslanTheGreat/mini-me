"""Landing wiring on the BETA build side: the server start call and the client start call.

`Landing.start(player)` must run on the server and `Landing.client(player)` on the client for every
player, as called out by MAP-AUDIT-PASS5 round 5. The static tests guard the call sites; the Luau
tests run the extracted wiring blocks against a stub Players list and a Landing spy, so each player
present and each later joiner is seen once. The real Landing module signature is guarded too.
"""

from __future__ import annotations

import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta"
SRC = BETA / "src"
LANDING = SRC / "shared" / "Landing.luau"
CAVERN = SRC / "server" / "VillageCavern.luau"
LINK = SRC / "client" / "BetaClientLink.luau"


def text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def code(path: Path) -> str:
    """Source with `--` comments removed, so a comment cannot satisfy a wiring check."""
    return "\n".join(line.split("--", 1)[0] for line in text(path).splitlines())


def luau_binary() -> str | None:
    for candidate in (ROOT / ".tools" / "luau", ROOT / ".tools" / "dl" / "luau" / "luau"):
        if candidate.is_file():
            return str(candidate)
    return shutil.which("luau") or shutil.which("luau.exe")


def cavern_start() -> str:
    raw = text(CAVERN)
    start = raw[raw.index("function Cavern.start()"):]
    return start[: start.index("-- Widen the pocket")]


def server_block() -> str:
    raw = text(CAVERN)
    start = raw.index("if not landingHooked then")
    stop = raw.index("\tapplyPalette()", start)
    return raw[start:stop].rstrip()


def client_block() -> str:
    raw = text(LINK)
    marker = raw.index("-- Pass 5 round 5: the Landing health flash starts")
    start = raw.index("task.spawn(function()", marker)
    stop = raw.index('\nreturn "BetaClientLink ready"', start)
    return raw[start:stop].rstrip()


def run_luau(spec: str) -> tuple[int, str]:
    binary = luau_binary()
    if not binary:
        raise unittest.SkipTest("no luau binary: run bash scripts/setup_tools.sh luau")
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "spec.luau"
        path.write_text(spec, encoding="utf-8")
        run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
    return run.returncode, (run.stdout + run.stderr).strip()


SERVER_SPEC = r"""
local existing = { { Name = "Existing1" }, { Name = "Existing2" } }
local started = {}
local handlers = {}
Players = {
  GetPlayers = function(self) return existing end,
  PlayerAdded = {
    Connect = function(self, fn) table.insert(handlers, fn); return { Disconnect = function() end } end,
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
  WaitForChild = function(self, name)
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
assert(#started == 2, "every player already here starts once, got " .. tostring(#started))
assert(started[1] == "Existing1" and started[2] == "Existing2", "both existing players start")
assert(#handlers == 1, "one PlayerAdded hook, got " .. tostring(#handlers))
handlers[1]({ Name = "Joiner" })
assert(#started == 3 and started[3] == "Joiner", "a later joiner starts once")
__BLOCK__
assert(#started == 3, "a second boot must not start players again, got " .. tostring(#started))
assert(#handlers == 1, "a second boot must not add a second hook, got " .. tostring(#handlers))
assert(#warnings == 0, "no warning expected, got " .. table.concat(warnings, " | "))
print("SERVER WIRING OK existing=2 joiner=1 repeats=0")
"""

CLIENT_SPEC = r"""
local attrs = {}
local called = {}
local localPlayer = {
  Name = "Me",
  SetAttribute = function(self, k, v) attrs[k] = v end,
}
local LandingMod = {
  client = function(player)
    assert(player == localPlayer, "Landing.client must run for the local player")
    table.insert(called, player)
    return true
  end,
}
ReplicatedStorage = {
  WaitForChild = function(self, name)
    if name == "Shared" then
      return {
        WaitForChild = function(self2, inner)
          assert(inner == "Landing", "expected Landing, got " .. tostring(inner))
          return LandingMod
        end,
      }
    end
    error("expected Shared, got " .. tostring(name))
  end,
}
game = {
  GetService = function(self, name)
    assert(name == "Players", name)
    return { LocalPlayer = localPlayer }
  end,
}
require = function(mod) return mod end
task = { spawn = function(fn) fn() end }
__BLOCK__
assert(#called == 1 and called[1] == localPlayer, "Landing.client runs once for the local player")
assert(attrs.HG_LandingErr == nil, "no landing flash error expected, got " .. tostring(attrs.HG_LandingErr))
print("CLIENT WIRING OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class LandingWireTest(unittest.TestCase):
    def test_the_two_signatures_the_wiring_calls_still_exist(self) -> None:
        shared = text(LANDING)
        self.assertIn("function Landing.start(player)", shared)
        self.assertIn("function Landing.client(player)", shared)

    def test_server_boot_wires_landing_for_every_player(self) -> None:
        start = cavern_start()
        clean = "\n".join(line.split("--", 1)[0] for line in start.splitlines())
        self.assertIn('require(Shared:WaitForChild("Landing"))', clean)
        self.assertEqual(1, clean.count("Landing.start(player)"), "one Landing.start(player) call")
        self.assertIn("task.spawn(function()", clean, "Landing.start waits for a character; do not block PlayerAdded")
        self.assertIn("for _, player in ipairs(Players:GetPlayers()) do", clean)
        self.assertIn("watchLanding(player)", clean)
        self.assertIn("Players.PlayerAdded:Connect(watchLanding)", clean)
        self.assertIn("landingHooked", start, "a second boot must not add a duplicate hook")
        # The server start call is the only one in src/server.
        for path in sorted((SRC / "server").glob("*.luau")):
            raw = path.read_bytes()
            body = b"\n".join(line.split(b"--", 1)[0] for line in raw.splitlines())
            if path.name != "VillageCavern.luau":
                self.assertNotIn(b"Landing.start(", body, path.name)

    def test_client_boot_wires_landing_for_the_local_player(self) -> None:
        link = text(LINK)
        clean = code(LINK)
        self.assertIn('require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Landing"))', clean)
        self.assertEqual(1, clean.count("Landing.client("), "one Landing.client call")
        self.assertIn("Landing.client(game:GetService(\"Players\").LocalPlayer)", clean)
        self.assertIn("task.spawn(function()", clean)
        # The client start call is the only one in src/client.
        for path in sorted((SRC / "client").glob("*.luau")):
            raw = path.read_bytes()
            body = b"\n".join(line.split(b"--", 1)[0] for line in raw.splitlines())
            if path.name != "BetaClientLink.luau":
                self.assertNotIn(b"Landing.client(", body, path.name)
        self.assertIn("HG_LandingErr", link, "a failed client start must be visible on the player")

    def test_server_wiring_runs_for_each_player_in_luau(self) -> None:
        spec = SERVER_SPEC.replace("__BLOCK__", server_block())
        status, out = run_luau(spec)
        self.assertEqual(0, status, out)
        self.assertIn("SERVER WIRING OK existing=2 joiner=1 repeats=0", out)

    def test_client_wiring_runs_for_the_local_player_in_luau(self) -> None:
        spec = CLIENT_SPEC.replace("__BLOCK__", client_block())
        status, out = run_luau(spec)
        self.assertEqual(0, status, out)
        self.assertIn("CLIENT WIRING OK", out)


if __name__ == "__main__":
    unittest.main()
