"""Pass 12 round 18: RadiantRing.stop clears the ring seconds and parts attributes."""

from __future__ import annotations

import pathlib
import shutil
import subprocess
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "RadiantRing.luau"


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
local destroyed = 0
local function v3(x, y, z)
  local v = { X = x, Y = y, Z = z }
  return setmetatable(v, {
    __add = function(a, b) return v3(a.X + b.X, a.Y + b.Y, a.Z + b.Z) end,
    __sub = function(a, b) return v3(a.X - b.X, a.Y - b.Y, a.Z - b.Z) end,
  })
end
Vector3 = { new = v3 }
local cf = {}
cf.__mul = function(a) return a end
CFrame = {
  new = function(a, b, c)
    if type(a) == "table" then return setmetatable({ Position = a }, cf) end
    return setmetatable({ Position = v3(a, b, c) }, cf)
  end,
  Angles = function() return setmetatable({ Position = v3(0, 0, 0) }, cf) end,
}
Color3 = { fromRGB = function(r, g, b) return { R = r / 255, G = g / 255, B = b / 255 } end }
Enum = {
  Material = { Neon = "Neon" },
  PartType = { Cylinder = "Cylinder" },
  EasingStyle = { Sine = "Sine" },
  EasingDirection = { InOut = "InOut" },
}
TweenInfo = { new = function(sec, style, dir, repeatCount, reverse) return { sec = sec } end }
TweenService = { Create = function(_, obj, info, goals)
  return { Play = function() end, Cancel = function() end }
end }
Instance = { new = function(cls)
  local obj = { _class = cls, Destroy = function(self) destroyed += 1 end }
  return obj
end }
workspace = {}
local function link(kind, fn)
  local row = { kind = kind, fn = fn, linked = true }
  table.insert(LINKS, row)
  return { Disconnect = function() row.linked = false end }
end
local root = { Name = "HumanoidRootPart", Position = v3(0, 5, 0) }
local humanoid = { Health = 100, Died = { Connect = function(_, fn) return link("Died", fn) end } }
local character = {
  FindFirstChild = function(_, name) if name == "HumanoidRootPart" then return root end end,
  FindFirstChildOfClass = function(_, cls) if cls == "Humanoid" then return humanoid end end,
}
local player = {
  Character = character,
  SetAttribute = function(_, k, v) ATTRS[k] = v end,
  GetAttribute = function(_, k) return ATTRS[k] end,
  CharacterRemoving = { Connect = function(_, fn) return link("CharRemoving", fn) end },
}
Players = { LocalPlayer = player }
game = { GetService = function(_, name)
  if name == "Players" then return Players end
  if name == "TweenService" then return TweenService end
  return {}
end }
task = { delay = function(sec, fn) table.insert(DELAYS, { sec = sec, fn = fn }) end }
local function want(ok, msg)
  if not ok then error(msg, 2) end
end
"""

SPEC_STOP = r"""
want(Rings.play({}) == true, "play accepted")
want(ATTRS.HG_DawnRingActive == true, "active is true while playing")
want(ATTRS.HG_DawnRingSeconds == 8.0, "seconds set while playing")
want(ATTRS.HG_DawnRingParts == 10, "parts set while playing")
local ran = false
for i = #DELAYS, 1, -1 do
  if DELAYS[i].sec == Rings.DURATION then
    DELAYS[i].fn()
    ran = true
    break
  end
end
want(ran, "finish delay scheduled")
want(ATTRS.HG_DawnRingActive == false, "active is false after stop")
want(ATTRS.HG_DawnRingSeconds == 0, "seconds reset to 0, got " .. tostring(ATTRS.HG_DawnRingSeconds))
want(ATTRS.HG_DawnRingParts == 0, "parts reset to 0, got " .. tostring(ATTRS.HG_DawnRingParts))
want(destroyed == 1, "folder destroyed once, got " .. tostring(destroyed))
print("PASS12 R18 STOP OK")
"""


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass12Round18(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.stop = self.raw[self.raw.index("local function stop()"):]
        self.stop = self.stop[: self.stop.index("\nend\n") + 5]

    def test_stop_resets_seconds_and_parts_before_active(self) -> None:
        self.assertIn('player:SetAttribute("HG_DawnRingSeconds", 0)', self.stop)
        self.assertIn('player:SetAttribute("HG_DawnRingParts", 0)', self.stop)
        self.assertLess(self.stop.index('player:SetAttribute("HG_DawnRingSeconds", 0)'),
                        self.stop.index('player:SetAttribute("HG_DawnRingActive", false)'))
        self.assertLess(self.stop.index('player:SetAttribute("HG_DawnRingParts", 0)'),
                        self.stop.index('player:SetAttribute("HG_DawnRingActive", false)'))

    def test_stop_after_duration_clears_the_attributes_headless(self) -> None:
        self.assertIn('player:SetAttribute("HG_DawnRingSeconds", 0)', self.stop)
        self.run_headless(SPEC_STOP, "PASS12 R18 STOP OK")

    def test_play_still_reports_the_ring_values(self) -> None:
        self.assertIn('player:SetAttribute("HG_DawnRingSeconds", Rings.DURATION)', self.raw)
        self.assertIn('player:SetAttribute("HG_DawnRingParts", #state.parts)', self.raw)

    def run_headless(self, spec: str, marker: str) -> None:
        binary = luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        raw = self.raw.rstrip()
        raw = raw[: raw.rindex("return Rings")]
        source = SHIM + raw + "\n" + spec
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "ring12.spec.luau"
            path.write_text(source, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)


if __name__ == "__main__":
    unittest.main()
