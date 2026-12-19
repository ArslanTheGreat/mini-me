"""Pass 12 round 17: v794 GaleWind.play refuses negative/zero seconds before it starts.

Master made v794 movement the new baseline on 2026-12-17; later pass 17-23 movement file changes are
superseded. In v794 `Gale.play` checks `if seconds <= 0 then return false end` after `tonumber`; it has
no NaN/infinite guard.
"""

from __future__ import annotations

import pathlib
import shutil
import subprocess
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems" / "Client" / "GaleWind.luau"


def luau_binary() -> str | None:
    for candidate in (ROOT / ".tools" / "luau", ROOT / ".tools" / "dl" / "luau" / "luau"):
        if candidate.is_file():
            return str(candidate)
    return shutil.which("luau") or shutil.which("luau.exe")


SHIM = r"""
local OUT = {}
local realPrint = print
print = function(...)
  local parts = {}
  for i = 1, select("#", ...) do parts[#parts + 1] = tostring(select(i, ...)) end
  OUT[#OUT + 1] = table.concat(parts, " ")
  realPrint(...)
end
local ATTRS, DELAYS, LINKS = {}, {}, {}
local function link(kind, fn)
  local row = { kind = kind, fn = fn, linked = true }
  table.insert(LINKS, row)
  return { Disconnect = function() row.linked = false end }
end
local root = { Name = "HumanoidRootPart" }
local humanoid = { Health = 100, Died = { Connect = function(_, fn) return link("Died", fn) end } }
local character = {
  FindFirstChild = function(_, name) if name == "HumanoidRootPart" then return root end end,
  FindFirstChildOfClass = function(_, cls) if cls == "Humanoid" then return humanoid end end,
}
local rawTypeof = typeof
typeof = function(v)
  if v == character or v == root or v == humanoid then return "Instance" end
  return rawTypeof(v)
end
root.IsA = function(_, class) return class == "BasePart" end
local player = {
  Character = character,
  SetAttribute = function(_, k, v) ATTRS[k] = v end,
  GetAttribute = function(_, k) return ATTRS[k] end,
  CharacterRemoving = { Connect = function(_, fn) return link("CharRemoving", fn) end },
}
Players = { LocalPlayer = player }
game = { GetService = function(_, name) if name == "Players" then return Players end return {} end }
task = { delay = function(sec, fn) table.insert(DELAYS, { sec = sec, fn = fn }) end }
local function want(ok, msg)
  if not ok then error(msg, 2) end
end
"""

SPEC_BAD = r"""
want(Gale.play({ seconds = -math.huge }) == false, "negative infinite seconds is refused")
want(Gale.play({ seconds = -1 }) == false, "negative seconds is refused")
want(Gale.play({ seconds = 0 }) == false, "zero seconds is refused")
want(#DELAYS == 0, "no finish timer is scheduled, got " .. tostring(#DELAYS))
want(ATTRS.HG_GaleWindActive == nil, "no active attribute is set")
want(Gale.playing() == false, "nothing is playing")
print("PASS12 R17 BAD OK")
"""

SPEC_GOOD = r"""
want(Gale.play({ seconds = 6 }) == true, "a normal 6 s cast still plays")
want(Gale.playing() == true, "playing after a good cast")
want(ATTRS.HG_GaleWindActive == true, "active attribute set")
want(#DELAYS == 1, "one finish timer, got " .. tostring(#DELAYS))
want(DELAYS[1].sec == 6, "finish timer is 6 s, got " .. tostring(DELAYS[1].sec))
print("PASS12 R17 GOOD OK")
"""


class MapPass12Round17(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.play = self.raw[self.raw.index("function Gale.play("):]
        self.play = self.play[: self.play.index("\nend\n") + 5]

    def test_seconds_validation_is_before_state_and_timer(self) -> None:
        self.assertIn('local rawSeconds = payload.seconds; local seconds = if type(rawSeconds) == "number" or type(rawSeconds) == "string" then tonumber(rawSeconds) or Gale.SECONDS else Gale.SECONDS', self.play)
        self.assertIn("if seconds <= 0 then", self.play)
        self.assertNotIn("seconds ~= seconds", self.play)
        self.assertLess(self.play.index("if seconds <= 0 then"), self.play.index("local state = { links = {},"))
        self.assertLess(self.play.index("if seconds <= 0 then"), self.play.index("task.delay(seconds, finish)"))

    def test_nonpositive_seconds_are_refused_headless(self) -> None:
        self.assertIn("if seconds <= 0 then", self.play)
        self.run_headless(SPEC_BAD, "PASS12 R17 BAD OK")

    def test_valid_seconds_still_plays_headless(self) -> None:
        self.assertIn('local rawSeconds = payload.seconds; local seconds = if type(rawSeconds) == "number" or type(rawSeconds) == "string" then tonumber(rawSeconds) or Gale.SECONDS else Gale.SECONDS', self.play)
        self.run_headless(SPEC_GOOD, "PASS12 R17 GOOD OK")

    def run_headless(self, spec: str, marker: str) -> None:
        binary = luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        raw = self.raw.rstrip()
        raw = raw[: raw.rindex("return Gale")]
        source = SHIM + raw + "\n" + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "gale12.spec.luau"
            path.write_text(source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)


if __name__ == "__main__":
    unittest.main()
