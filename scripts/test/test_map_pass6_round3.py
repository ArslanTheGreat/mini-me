"""Pass 6 round 3: Seams and PhysicalMining measure rotated seam parts by their world corners."""

from __future__ import annotations

import pathlib
import shutil
import subprocess
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SEAMS = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "Seams.luau"
PHYSICAL = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "PhysicalMining.luau"


def luau_binary() -> str | None:
    for candidate in (ROOT / ".tools" / "luau", ROOT / ".tools" / "dl" / "luau" / "luau"):
        if candidate.is_file():
            return str(candidate)
    return shutil.which("luau") or shutil.which("luau.exe")


SHIM = r"""
local VecMT = {}
VecMT.__index = function(v, k)
  if k == "Magnitude" then return math.sqrt(v.X * v.X + v.Y * v.Y + v.Z * v.Z) end
  return VecMT[k]
end
VecMT.__add = function(a, b) return Vector3.new(a.X + b.X, a.Y + b.Y, a.Z + b.Z) end
VecMT.__sub = function(a, b) return Vector3.new(a.X - b.X, a.Y - b.Y, a.Z - b.Z) end
VecMT.__mul = function(a, b)
  if type(a) == "number" then return Vector3.new(a * b.X, a * b.Y, a * b.Z) end
  if type(b) == "number" then return Vector3.new(a.X * b, a.Y * b, a.Z * b) end
  return Vector3.new(a.X * b.X, a.Y * b.Y, a.Z * b.Z)
end
Vector3 = {}
function Vector3.new(x, y, z) return setmetatable({ X = x or 0, Y = y or 0, Z = z or 0 }, VecMT) end
local CFMT = {}
CFMT.__index = CFMT
function CFMT:PointToObjectSpace(at)
  local d = Vector3.new(at.X - self.Position.X, at.Y - self.Position.Y, at.Z - self.Position.Z)
  local c, s = self._c, self._s
  return Vector3.new(c * d.X - s * d.Z, d.Y, s * d.X + c * d.Z)
end
function CFMT:PointToWorldSpace(p)
  local c, s = self._c, self._s
  return Vector3.new(c * p.X + s * p.Z + self.Position.X, p.Y + self.Position.Y, -s * p.X + c * p.Z + self.Position.Z)
end
CFrame = {}
function CFrame.new(x, y, z)
  local pos
  if type(x) == "table" and x.X then pos = x else pos = Vector3.new(x or 0, y or 0, z or 0) end
  return setmetatable({ Position = pos, _c = 1, _s = 0 }, CFMT)
end
function CFrame.Angles(x, y, z)
  local yaw = y or 0
  return setmetatable({ Position = Vector3.new(0, 0, 0), _c = math.cos(yaw), _s = math.sin(yaw) }, CFMT)
end
local function mulCF(a, b)
  local bpos = b.Position
  local ca, sa, cb, sb = a._c, a._s, b._c, b._s
  local pos = Vector3.new(ca * bpos.X + sa * bpos.Z + a.Position.X, bpos.Y + a.Position.Y, -sa * bpos.X + ca * bpos.Z + a.Position.Z)
  return setmetatable({ Position = pos, _c = ca * cb - sa * sb, _s = ca * sb + sa * cb }, CFMT)
end
CFMT.__mul = function(a, b) return mulCF(a, b) end

local MODELS = {}
local function newPart(name, pos, size, cf)
  local p = { Name = name, Position = pos, Size = size, CFrame = cf or CFrame.new(pos), _children = {}, Parent = false }
  function p:IsA(c) return c == "BasePart" end
  return p
end
local function addChild(parent, child)
  child.Parent = parent
  table.insert(parent._children, child)
  return child
end
local function descendants(node, out)
  for _, c in ipairs(node._children or {}) do
    table.insert(out, c)
    descendants(c, out)
  end
  return out
end
local function newModel(name, attrs)
  local m = { Name = name, _attrs = {}, _children = {}, Parent = false }
  for k, v in pairs(attrs or {}) do m._attrs[k] = v end
  function m:IsA(c) return c == "Model" end
  function m:GetAttribute(k) return self._attrs[k] end
  function m:SetAttribute(k, v) self._attrs[k] = v end
  function m:GetPivot() return CFrame.new(self._children[1].Position) end
  function m:GetDescendants() return descendants(self, {}) end
  return m
end
workspace = {
  GetDescendants = function()
    local out = {}
    for _, m in ipairs(MODELS) do table.insert(out, m) end
    return out
  end,
}
Vector3.zero = Vector3.new(0, 0, 0)
local rawTypeof = typeof
typeof = function(v)
  if type(v) == "table" then
    local mt = getmetatable(v)
    if mt == CFMT then return "CFrame" end
    if mt == VecMT then return "Vector3" end
    if type(v.IsA) == "function" then return "Instance" end
  end
  return rawTypeof(v)
end
local function want(ok, what) if not ok then error("BAD " .. what) end end
local function near(a, b) return math.abs(a - b) < 0.001 end
"""

SETUP = r"""
Seams = (function()
__SEAMS__
end)()
__PHYSICAL_BOX__
"""

SPEC_SEAMS = r"""
local seam = newModel("W03_Rotated", { SeamTier = 1, Spent = false })
local part = newPart("Cut face", Vector3.new(10, 5, 20), Vector3.new(4, 2, 6), CFrame.new(Vector3.new(10, 5, 20)) * CFrame.Angles(0, math.rad(90), 0))
addChild(seam, part)
MODELS = { seam }
local entry = Seams.all()[1]
want(entry ~= nil, "rotated seam found")
want(near(entry.size.X, 6) and near(entry.size.Y, 2) and near(entry.size.Z, 4),
  "rotated size is world corners 6 x 2 x 4, got " .. tostring(entry.size.X) .. " x " .. tostring(entry.size.Y) .. " x " .. tostring(entry.size.Z))
want(near(entry.point.X, 10) and near(entry.point.Y, 6) and near(entry.point.Z, 20), "top point is y 6 over the rotated box")
local face = Seams.faceOf(entry, Vector3.new(30, 5, 20))
want(near(face.X, 13) and near(face.Y, 5) and near(face.Z, 20),
  "face follows rotated corner x 13, got " .. tostring(face.X) .. "," .. tostring(face.Y) .. "," .. tostring(face.Z))
local _, dist, _, nearestFace = Seams.nearest(Vector3.new(30, 5, 20), 50)
want(near(dist, 17) and near(nearestFace.X, 13), "nearest distance uses rotated face, got " .. tostring(dist))
print("PASS6 R3 SEAMS OK")
"""

SPEC_PHYSICAL = r"""
local seam = newModel("W03_Rotated", { SeamTier = 1, Spent = false })
local part = newPart("Cut face", Vector3.new(10, 5, 20), Vector3.new(4, 2, 6), CFrame.new(Vector3.new(10, 5, 20)) * CFrame.Angles(0, math.rad(90), 0))
addChild(seam, part)
local cf, size = seamBox(seam)
want(cf ~= nil and size ~= nil, "PhysicalMining seamBox returns a box")
want(near(size.X, 6) and near(size.Y, 2) and near(size.Z, 4),
  "PhysicalMining rotated size matches 6 x 2 x 4, got " .. tostring(size.X) .. " x " .. tostring(size.Y) .. " x " .. tostring(size.Z))
want(near(cf.Position.X, 10) and near(cf.Position.Y, 5) and near(cf.Position.Z, 20), "PhysicalMining box centre matches")
local face = Seams.closestOnBox(cf, size, Vector3.new(30, 5, 20))
want(near(face.X, 13), "PhysicalMining box face reaches x 13, got " .. tostring(face.X))
print("PASS6 R3 PHYSICAL OK")
"""


class MapPass6Round3(unittest.TestCase):
    def setUp(self) -> None:
        self.seams = SEAMS.read_text(encoding="utf-8")
        self.physical = PHYSICAL.read_text(encoding="utf-8")
        box_start = self.physical.index("local function seamBox(m: Model): (CFrame?, Vector3?)")
        box_end = self.physical.index("-- Returns the seam, its facing score", box_start)
        self.box = self.physical[box_start:box_end]

    def test_both_boxes_take_all_eight_rotated_corners(self) -> None:
        for text in (self.seams, self.physical):
            self.assertIn("for sx = -1, 1, 2 do", text)
            self.assertIn("for sy = -1, 1, 2 do", text)
            self.assertIn("for sz = -1, 1, 2 do", text)
            self.assertIn("cf:PointToWorldSpace(Vector3.new(half.X * sx, half.Y * sy, half.Z * sz))", text)
            self.assertIn("if cf and type(cf.PointToWorldSpace) == \"function\" then", text)
        self.assertIn("d.Position - half", self.seams)
        self.assertIn("d.Position - half", self.physical)

    def run_spec(self, spec: str, marker: str) -> None:
        binary = luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        setup = SETUP.replace("__SEAMS__", self.seams.rstrip()).replace("__PHYSICAL_BOX__", self.box.rstrip())
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "seam_box.spec.luau"
            path.write_text(SHIM + "\n" + setup + "\n" + spec, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_seams_all_and_face_use_rotated_corners(self) -> None:
        self.run_spec(SPEC_SEAMS, "PASS6 R3 SEAMS OK")

    def test_physical_mining_seam_box_matches_rotated_corners(self) -> None:
        self.run_spec(SPEC_PHYSICAL, "PASS6 R3 PHYSICAL OK")


if __name__ == "__main__":
    unittest.main()
