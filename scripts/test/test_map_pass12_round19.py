"""Pass 12 round 19: GaleWind.stop clears the visual timer, active flag and Gale counters.

Master made v794 movement the new baseline on 2026-12-17; later pass 17-23 movement file changes are
superseded. In v794 `stop()` set `HG_GaleVisualUntil` to 0 and `HG_GaleWindActive` to false and left
`HG_GaleWindSeconds` and `HG_GaleWindParts` as last set. Pass 25 round 14 (fix commit f3c774bd) makes
`stop()` also clear `HG_GaleWindSeconds`, `HG_GaleAirJump` and `HG_GaleWindParts` to 0.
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

SPEC_DELAY = r"""
want(Gale.play({ seconds = 6 }) == true, "play accepted")
want(ATTRS.HG_GaleWindSeconds == 6, "seconds set while playing")
want(ATTRS.HG_GaleWindParts == 0, "parts set while playing")
DELAYS[#DELAYS].fn()
want(Gale.playing() == false, "not playing after the finish delay")
want(ATTRS.HG_GaleWindActive == false, "active false after stop")
want(ATTRS.HG_GaleVisualUntil == 0, "visual until cleared")
want(ATTRS.HG_GaleWindSeconds == 0, "pass 25 round 14 stop clears seconds, got " .. tostring(ATTRS.HG_GaleWindSeconds))
print("PASS12 R19 DELAY OK")
"""

SPEC_DIED = r"""
want(Gale.play({ seconds = 6 }) == true, "play accepted")
local died = nil
for _, row in ipairs(LINKS) do
  if row.kind == "Died" and row.linked then died = row end
end
want(died ~= nil, "Died link connected")
died.fn()
want(ATTRS.HG_GaleWindActive == false, "active false after Died")
want(ATTRS.HG_GaleVisualUntil == 0, "visual until cleared after Died")
want(ATTRS.HG_GaleWindSeconds == 0, "pass 25 round 14 stop clears seconds, got " .. tostring(ATTRS.HG_GaleWindSeconds))
print("PASS12 R19 DIED OK")
"""


class MapPass12Round19(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.stop = self.raw[self.raw.index("local function stop()"):]
        self.stop = self.stop[: self.stop.index("\nend\n") + 5]

    def test_stop_resets_visual_and_active(self) -> None:
        self.assertIn('player:SetAttribute("HG_GaleVisualUntil", 0)', self.stop)
        self.assertIn('player:SetAttribute("HG_GaleWindActive", false)', self.stop)
        self.assertIn('player:SetAttribute("HG_GaleWindSeconds", 0)', self.stop)
        self.assertIn('player:SetAttribute("HG_GaleAirJump", 0)', self.stop)
        self.assertIn('player:SetAttribute("HG_GaleWindParts", 0)', self.stop)
        self.assertLess(self.stop.index('player:SetAttribute("HG_GaleVisualUntil", 0)'),
                        self.stop.index('player:SetAttribute("HG_GaleWindActive", false)'))

    def test_finish_delay_clears_the_attributes_headless(self) -> None:
        self.assertIn('player:SetAttribute("HG_GaleVisualUntil", 0)', self.stop)
        self.run_headless(SPEC_DELAY, "PASS12 R19 DELAY OK")

    def test_died_clears_the_attributes_headless(self) -> None:
        self.assertIn('player:SetAttribute("HG_GaleWindActive", false)', self.stop)
        self.run_headless(SPEC_DIED, "PASS12 R19 DIED OK")

    def run_headless(self, spec: str, marker: str) -> None:
        binary = luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        raw = self.raw.rstrip()
        raw = raw[: raw.rindex("return Gale")]
        source = SHIM + raw + "\n" + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "gale12s.spec.luau"
            path.write_text(source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)


if __name__ == "__main__":
    unittest.main()
