"""Pass 5 round 8: Seams.all measures the seam's own parts and leaves the Cracks folder out."""

from __future__ import annotations

import pathlib
import shutil
import subprocess
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SEAMS = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "Seams.luau"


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
function CFMT:PointToObjectSpace(at) return at - self.Position end
function CFMT:PointToWorldSpace(p) return p + self.Position end
CFrame = {}
function CFrame.new(x, y, z)
  if type(x) == "table" and x.X then return setmetatable({ Position = x }, CFMT) end
  return setmetatable({ Position = Vector3.new(x or 0, y or 0, z or 0) }, CFMT)
end
CFrame.new = CFrame.new

local MODELS = {}
local GB_CALLS = 0
local function newPart(name, pos, size)
  local p = { Name = name, Position = pos, Size = size, _children = {}, Parent = false }
  function p:IsA(c) return c == "BasePart" end
  return p
end
local function newFolder(name, parent)
  local f = { Name = name, _children = {}, Parent = parent or false }
  function f:IsA(c) return c == "Folder" end
  return f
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
  function m:GetBoundingBox()
    GB_CALLS += 1
    local min, max
    for _, d in ipairs(self:GetDescendants()) do
      if d:IsA("BasePart") then
        local lo = d.Position - d.Size * 0.5
        local hi = d.Position + d.Size * 0.5
        if not min then min, max = lo, hi
        else
          min = Vector3.new(math.min(min.X, lo.X), math.min(min.Y, lo.Y), math.min(min.Z, lo.Z))
          max = Vector3.new(math.max(max.X, hi.X), math.max(max.Y, hi.Y), math.max(max.Z, hi.Z))
        end
      end
    end
    return CFrame.new((min + max) * 0.5), max - min
  end
  return m
end
local function addCracks(model, pos, size)
  local folder = newFolder("Cracks", model)
  addChild(model, folder)
  local crack = newPart("Crack mark", pos, size)
  addChild(folder, crack)
  return folder, crack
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
"""

SETUP = r"""
Seams = (function()
__SOURCE__
end)()
"""

SPEC_FIXED = r"""
local seam = newModel("W03_Seam", { SeamTier = 1, Spent = false })
addChild(seam, newPart("Cut face", Vector3.new(10, 30, 20), Vector3.new(4, 6, 8)))
MODELS = { seam }

local first = Seams.all()
want(#first == 1, "one seam found")
want(first[1].size.X == 4 and first[1].size.Y == 6 and first[1].size.Z == 8, "box size from own parts")
want(first[1].point.X == 10 and first[1].point.Y == 33 and first[1].point.Z == 20, "top point from own box")
local beforeSize = first[1].size
local beforePoint = first[1].point
local beforeBox = first[1].box

addCracks(seam, Vector3.new(60, 30, 20), Vector3.new(40, 4, 4))
local second = Seams.all()
want(GB_CALLS == 0, "Seams.all never calls GetBoundingBox, which includes Cracks")
want(second[1].size.X == beforeSize.X and second[1].size.Y == beforeSize.Y and second[1].size.Z == beforeSize.Z,
  "Cracks folder does not grow the box")
want(second[1].point.X == beforePoint.X and second[1].point.Y == beforePoint.Y and second[1].point.Z == beforePoint.Z,
  "Cracks folder does not move the top point")
want(second[1].box.Position.X == beforeBox.Position.X and second[1].box.Position.Y == beforeBox.Position.Y
  and second[1].box.Position.Z == beforeBox.Position.Z, "Cracks folder does not move the box centre")
print("PASS5 R8 FIXED OK")
"""

SPEC_FACE = r"""
local seam = newModel("W03_Seam", { SeamTier = 3, Spent = false })
addChild(seam, newPart("Cut face", Vector3.new(0, 0, 0), Vector3.new(4, 4, 4)))
MODELS = { seam }
local at = Vector3.new(20, 0, 0)
local before = Seams.all()[1]
local beforeFace = Seams.faceOf(before, at)
want(beforeFace.X == 2 and beforeFace.Y == 0 and beforeFace.Z == 0, "face before cracks sits on the own box edge")
addCracks(seam, Vector3.new(20, 0, 0), Vector3.new(10, 4, 4))
local after = Seams.all()[1]
local afterFace = Seams.faceOf(after, at)
want(afterFace.X == beforeFace.X and afterFace.Y == beforeFace.Y and afterFace.Z == beforeFace.Z,
  "face point does not drift toward the cracks")
want(after.point.Y == before.point.Y, "pointOf stays on the own top face")
print("PASS5 R8 FACE OK")
"""

SPEC_NEAREST = r"""
local seam = newModel("W03_Seam", { SeamTier = 1, Spent = false })
addChild(seam, newPart("Cut face", Vector3.new(5, 5, 5), Vector3.new(2, 2, 2)))
MODELS = { seam }
local at = Vector3.new(15, 5, 5)
local model, dist, tier, face = Seams.nearest(at, 50)
want(model == seam and tier == "1", "nearest finds the seam before the break")
want(dist == 9 and face.X == 6, "nearest distance to own face is 9, got " .. tostring(dist))
addCracks(seam, Vector3.new(30, 5, 5), Vector3.new(20, 2, 2))
local model2, dist2, tier2, face2 = Seams.nearest(at, 50)
want(model2 == seam and dist2 == dist and face2.X == face.X and face2.Y == face.Y and face2.Z == face.Z,
  "nearest face stays fixed with Cracks present")
want(Seams.pointOf(seam).Y == 6, "pointOf stays on the own top face")
print("PASS5 R8 NEAREST OK")
"""


class MapPass5Round8(unittest.TestCase):
    def setUp(self) -> None:
        self.source = SEAMS.read_text(encoding="utf-8")

    def test_seam_box_excludes_cracks_and_never_calls_get_bounding_box(self) -> None:
        for phrase in (
            "local function seamBox(item): (CFrame?, Vector3?)",
            'if d:IsA("BasePart") and not (d.Parent and d.Parent.Name == "Cracks") then',
            "local ok, gotCF, gotSize = pcall(seamBox, item)",
            "point = boxCF.Position + Vector3.new(0, gotSize.Y * 0.5, 0)",
        ):
            self.assertIn(phrase, self.source, phrase)
        code = "\n".join(line.split("--", 1)[0] for line in self.source.splitlines())
        self.assertNotIn("GetBoundingBox", code)
        self.assertIn("for _, item in ipairs(workspace:GetDescendants()) do", self.source)
        self.assertIn('if item:IsA("Model") and item:GetAttribute("SeamTier") ~= nil then', self.source)

    def run_spec(self, spec: str, marker: str) -> None:
        binary = luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = SETUP.replace("__SOURCE__", self.source.rstrip())
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "seams.spec.luau"
            path.write_text(SHIM + "\n" + source + "\n" + spec, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_box_and_top_point_stay_fixed_after_cracks_are_added(self) -> None:
        self.run_spec(SPEC_FIXED, "PASS5 R8 FIXED OK")

    def test_face_and_nearest_point_stay_fixed_after_cracks_are_added(self) -> None:
        self.run_spec(SPEC_FACE, "PASS5 R8 FACE OK")
        self.run_spec(SPEC_NEAREST, "PASS5 R8 NEAREST OK")


if __name__ == "__main__":
    unittest.main()
