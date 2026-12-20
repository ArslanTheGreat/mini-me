"""NPC pass 1: research-backed R6 rebuild, placement, talk flow and no head labels.

Source checks read the real BETA files and the HL/LM map copies. The headless Luau checks run
People.build/stand/walkLoop/heartbeat, NpcTalk.start/prompt/close-notify and TalkBox.hide with
fake Roblox services. No Studio and no Play frames exist in this workspace: TEST ONLY.
"""

from __future__ import annotations

import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
BETA = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


def code_only(source: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in source.splitlines())


def luau_binary() -> str | None:
    for candidate in (
        ROOT / ".tools" / "luau",
        ROOT / ".tools" / "luau.exe",
        ROOT / ".tools" / "dl" / "luau" / "luau",
        ROOT / ".tools" / "dl" / "luau" / "luau.exe",
    ):
        if candidate.is_file():
            return str(candidate)
    return shutil.which("luau") or shutil.which("luau.exe")


SHIRTS = {6728405745, 80479989846578, 15731673609, 12814588593, 987696890, 23784268, 6714776044,
          121992352935793, 112878033548602}
PANTS = {11199196921, 6185594263, 4128128295, 5346881935}


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class NpcPass1Source(unittest.TestCase):
    def setUp(self) -> None:
        self.people = text(BETA / "server" / "People.luau")
        self.town = text(BETA / "server" / "TownFolk.luau")
        self.talk = text(BETA / "server" / "NpcTalk.luau")
        self.box = text(BETA / "client" / "TalkBox.luau")
        self.dresser = text(BETA / "server" / "TownDresser.luau")
        self.well = text(BETA / "server" / "DeepWell.luau")
        self.motion = text(BETA / "client" / "WorldMotionClient.luau")

    def test_people_builds_stock_r6_only(self) -> None:
        code = code_only(self.people)
        self.assertIn("Players:CreateHumanoidModelFromDescription(desc, Enum.HumanoidRigType.R6)", code)
        self.assertNotIn("HumanoidRigType.R15", code)
        for old_anim in ("507766666", "507777826", "2506281703", "507770677", "LoadAnimation"):
            self.assertNotIn(old_anim, code, old_anim)
        self.assertIn("desc.HeightScale = 1", code)
        self.assertIn("desc.BodyTypeScale = 0", code)
        self.assertIn('model:SetAttribute("PersonRig", "R6")', code)

    def test_people_adds_no_welded_parts_and_no_head_labels(self) -> None:
        code = code_only(self.people)
        for gone in ("Weld", "WeldConstraint", "Instance.new(\"Part\")", "NameBoard", "BubbleBoard",
                     "Hair", "Hat", "Apron", "Stool", "Lantern", "SurfaceAppearance", "Trail",
                     "ParticleEmitter", "Beam"):
            self.assertNotIn(gone, code, gone)
        self.assertIn("humanoid.NameDisplayDistance = 0", code)
        self.assertIn("humanoid.HealthDisplayDistance = 0", code)
        self.assertIn("humanoid.DisplayDistanceType = Enum.HumanoidDisplayDistanceType.None", code)
        self.assertIn('if not root or not foot then', code)
        self.assertIn('"Left Leg"', code)

    def test_people_writes_joint_c0_only(self) -> None:
        code = code_only(self.people)
        self.assertNotIn(".Transform", code)
        for joint in ("RootJoint", "Neck", "Left Shoulder", "Right Shoulder", "Left Hip", "Right Hip"):
            self.assertIn(f'"{joint}"', code)
        for fn in ("local function rigOf", "local function animateIdle", "local function animateWalk",
                   "local function turnBody"):
            self.assertIn(fn, code)
        self.assertIn("root.Anchored = true", code)
        self.assertIn("joint.C0", code)
        self.assertIn("People.sit", code)
        self.assertNotIn("Weld", code)

    def test_catalog_clothing_ids_are_the_verified_public_classic_ids(self) -> None:
        folk = self.town[self.town.index("local FOLK = {"):self.town.index("local function floorAt")]
        shirts = [int(v) for v in re.findall(r"shirtId = (\d+)", folk)]
        pants = [int(v) for v in re.findall(r"pantsId = (\d+)", folk)]
        self.assertEqual(9, len(shirts), "all nine folk need a classic shirt id")
        self.assertEqual(9, len(pants), "all nine folk need a classic pants id")
        self.assertTrue(set(shirts) <= SHIRTS, sorted(set(shirts) - SHIRTS))
        self.assertTrue(set(pants) <= PANTS, sorted(set(pants) - PANTS))
        girl = self.well[self.well.index("local GIRL_LOOK = {"):self.well.index("local function buildGirl")]
        for value in re.findall(r"(?:shirtId|pantsId) = (\d+)", girl):
            self.assertTrue(int(value) in SHIRTS or int(value) in PANTS, value)

    def test_folk_are_debunched_and_face_the_path_or_landmark(self) -> None:
        folk = self.town[self.town.index("local FOLK = {"):self.town.index("local function floorAt")]
        rows = re.findall(r"id = \"([^\"]+)\".*?x = (\d+),\s*z = (\d+),.*?face = Vector3\.new\((\d+), 0, (\d+)\)",
                          folk, re.S)
        self.assertEqual(9, len(rows), rows)
        spots = {}
        for ident, x, z, fx, fz in rows:
            if ident in ("walker_one", "walker_two"):
                continue
            spots[ident] = (int(x), int(z))
            self.assertNotEqual((int(x), int(z)), (int(fx), int(fz)), ident)
        self.assertEqual(7, len(spots))
        for a in spots:
            for b in spots:
                if a < b:
                    d = ((spots[a][0] - spots[b][0]) ** 2 + (spots[a][1] - spots[b][1]) ** 2) ** 0.5
                    self.assertGreaterEqual(d, 10.0, f"{a} and {b} are {d:.1f} studs apart")
        self.assertEqual({"shopkeeper": (4232, 791), "queue_one": (4200, 790), "queue_two": (4200, 808),
                          "well_keeper": (4188, 776), "smith": (4170, 785), "sweeper": (4176, 812),
                          "sitter": (4218, 786)}, spots)

    def test_npctalk_generic_prompt_real_name_and_close_memory(self) -> None:
        code = code_only(self.talk)
        self.assertIn('NpcTalk.PROMPT = "Villager"', code)
        self.assertIn("prompt.ObjectText = NpcTalk.PROMPT", code)
        self.assertNotIn("prompt.ObjectText = displayName", code)
        self.assertIn('local displayName = nameFor(model)', code)
        self.assertIn('remote:FireClient(player, displayName, lines)', code)
        self.assertIn('model:GetAttribute("PersonName")', code)
        self.assertIn('remote.OnServerEvent:Connect(function(player, action)', code)
        self.assertIn('if action == "closed" then', code)
        self.assertIn('last[player] = nil', code)

    def test_npctalk_skips_card_only_girls(self) -> None:
        code = code_only(self.talk)
        self.assertIn('if string.sub(model.Name, 1, 5) == "Girl_" then', code)
        self.assertIn('if parent.Name == "DeepWellGirls" then', code)
        self.assertIn("return false", code)

    def test_talkbox_tells_server_on_manual_close(self) -> None:
        code = code_only(self.box)
        self.assertIn("local remote = nil", code)
        self.assertLess(code.index("local remote = nil"), code.index("function TalkBox.hide()"))
        self.assertLess(code.index("function TalkBox.hide()"), code.index('remote = ReplicatedStorage:WaitForChild("HG_Talk", 30)'))
        hide = code[code.index("function TalkBox.hide()"):code.index("local function build()")]
        self.assertIn('remote:FireServer("closed")', hide)
        self.assertIn("pcall(function()", hide)
        self.assertLess(hide.index('remote:FireServer("closed")'), hide.index("giveWalkBack()"))

    def test_dresser_and_deepwell_have_no_welded_fake_parts(self) -> None:
        dress = code_only(self.dresser)
        for gone in ("Weld", "WeldConstraint", "Instance.new(\"Part\")", "Heartbeat", "Transform =",
                     "Accent sash", "buildProp", "dressOne"):
            self.assertNotIn(gone, dress, gone)
        self.assertIn("no welded parts added", dress)
        girl = self.well[self.well.index("local function buildGirl"):self.well.index("DeepWell.girls = {}")]
        for gone in ("Weld", "WeldConstraint", "Gem", "UpperTorso", "Instance.new(\"Part\")"):
            self.assertNotIn(gone, girl, gone)
        self.assertIn("GIRL_LOOK", self.well)

    def test_worldmotionclient_leaves_r6_people_to_people_and_writes_no_transform(self) -> None:
        code = code_only(self.motion)
        self.assertNotIn(".Transform", code)
        self.assertIn('m:GetAttribute("PersonId") ~= nil', code)
        self.assertIn("local person = m:IsA(\"Model\") and", code)
        self.assertIn("c.joint.C0 = c.base * CFrame.Angles(s * c.cfg.amp, 0, 0)", code)
        self.assertNotIn("Right Shoulder.Transform", code)

    def test_quest_prompts_do_not_reveal_names(self) -> None:
        for branch in (BETA / "server" / "Guidance.luau", MAP / "Server" / "Guidance.luau"):
            source = text(branch)
            self.assertNotIn('{ bodyOf(marlow), "Marlow" }', source)
            self.assertNotIn('{ bodyOf(sedge), "Sedge" }', source)
            self.assertNotIn('{ bodyOf(bram), "Bram" }', source)
            self.assertEqual(3, source.count('"Villager"'), branch)

    def test_map_copies_match_beta(self) -> None:
        for layer, name in (("Server", "People.luau"), ("Server", "TownFolk.luau"),
                            ("Server", "NpcTalk.luau"), ("Server", "TownDresser.luau"),
                            ("Server", "DeepWell.luau"), ("Client", "TalkBox.luau"),
                            ("Client", "WorldMotionClient.luau")):
            self.assertEqual(text(MAP / layer / name), text(BETA / ("server" if layer == "Server" else "client") / name),
                             f"{layer}/{name}")


PEOPLE_SHIM = r"""
local NOW = 0
local PART_CREATIONS = 0
local IN_ENGINE = false
local CAPTURED_RIG = nil
local CAPTURED_DESC = nil
local MOVES = {}
local HEARTBEAT = {}
local WORKSPACE_REF = nil
local BASE_CF = { tag = "base_cf" }

local function vec(x, y, z)
  local v = { X = x or 0, Y = y or 0, Z = z or 0 }
  function v.Unit()
    return v
  end
  setmetatable(v, {
    __add = function(a, b) return vec(a.X + b.X, a.Y + b.Y, a.Z + b.Z) end,
    __sub = function(a, b) return vec(a.X - b.X, a.Y - b.Y, a.Z - b.Z) end,
    __mul = function(a, b)
      if type(b) == "number" then return vec(a.X * b, a.Y * b, a.Z * b) end
      return vec(a.X * b.X, a.Y * b.Y, a.Z * b.Z)
    end,
    __index = function(t, k)
      if k == "Magnitude" then return math.sqrt(t.X * t.X + t.Y * t.Y + t.Z * t.Z) end
      return nil
    end,
  })
  return v
end
local Vector3 = { new = function(x, y, z) return vec(x, y, z) end }
Vector3.zero = vec(0, 0, 0)

local cfMul
local function makeCF(x, y, z, look)
  local o = { tag = "cf", X = x or 0, Y = y or 0, Z = z or 0, Position = vec(x, y, z), LookVector = look or vec(0, 0, -1) }
  function o:Lerp(other, alpha) return other end
  function o:VectorToObjectSpace(p) return p end
  setmetatable(o, { __mul = function(a, b) return cfMul(a, b) end })
  return o
end
local CFrame = {}
function CFrame.new(x, y, z) return makeCF(x, y, z) end
function CFrame.Angles(rx, ry, rz) return { tag = "angles", rx = rx or 0, ry = ry or 0, rz = rz or 0 } end
function CFrame.lookAt(a, b)
  local d = vec((b.X or 0) - (a.X or 0), (b.Y or 0) - (a.Y or 0), (b.Z or 0) - (a.Z or 0))
  if d.Magnitude < 0.001 then d = vec(0, 0, -1) end
  local l = d.Unit()
  return makeCF(a.X, a.Y, a.Z, l)
end
cfMul = function(a, b)
  if a and a.tag == "angles" then return makeCF(0, 0, 0, vec(0, 0, -1)) end
  return makeCF(a and a.X or 0, a and a.Y or 0, a and a.Z or 0, a and a.LookVector or vec(0, 0, -1))
end
BASE_CF = makeCF(0, 0, 0)

local Color3 = { fromRGB = function(r, g, b) return { R = r or 0, G = g or 0, B = b or 0 } end }
local Vector2 = { new = function(x, y) return { X = x or 0, Y = y or 0 } end }
local UDim2 = { fromScale = function(x, y) return { X = x, Y = y } end,
  new = function(xs, xo, ys, yo) return { XS = xs, XO = xo, YS = ys, YO = yo } end }
local UDim = { new = function(s, o) return { S = s, O = o } end }
local RaycastParams = { new = function() return {} end }
local function enumSub()
  local sub = {}
  return setmetatable(sub, { __index = function(s, k) local v = { Name = k }; rawset(s, k, v); return v end })
end
local Enum = setmetatable({}, { __index = function(t, k) local sub = enumSub(); rawset(t, k, sub); return sub end })

local function newInstance(class)
  local o = { Name = "", _children = {}, _attrs = {} }
  rawset(o, "_class", class)
  function o:IsA(c)
    if c == class then return true end
    if class == "Part" and c == "BasePart" then return true end
    if class == "Motor6D" and (c == "JointInstance" or c == "Instance") then return true end
    return c == "Instance"
  end
  function o:GetChildren() return self._children end
  function o:GetDescendants()
    local out = {}
    local function walk(node)
      for _, child in ipairs(node._children) do
        table.insert(out, child)
        walk(child)
      end
    end
    walk(self)
    return out
  end
  function o:FindFirstChild(name, recursive)
    for _, child in ipairs(self._children) do
      if child.Name == name then return child end
    end
    if recursive then
      for _, child in ipairs(self._children) do
        local found = child:FindFirstChild(name, true)
        if found then return found end
      end
    end
    return nil
  end
  function o:FindFirstChildOfClass(class)
    for _, child in ipairs(self._children) do
      if child:IsA(class) then return child end
    end
    return nil
  end
  function o:SetAttribute(k, v) self._attrs[k] = v end
  function o:GetAttribute(k) return self._attrs[k] end
  function o:Destroy() end
  function o:SetStateEnabled() end
  function o:MoveTo(target) table.insert(MOVES, target) end
  function o:IsDescendantOf(ancestor)
    local node = rawget(self, "_parent")
    while node ~= nil do
      if node == ancestor then return true end
      node = rawget(node, "_parent")
    end
    if WORKSPACE_REF ~= nil and ancestor == WORKSPACE_REF and rawget(self, "_parent") ~= nil then
      return true
    end
    return false
  end
  function o:PivotTo(cf)
    rawset(self, "_pivot", cf)
    local root = self:FindFirstChild("HumanoidRootPart")
    if root then rawset(root, "CFrame", cf) end
  end
  function o:GetPivot()
    return rawget(self, "_pivot") or CFrame.new(0, 0, 0)
  end
  setmetatable(o, {
    __index = function(t, k)
      if k == "Parent" then return rawget(t, "_parent") end
      return nil
    end,
    __newindex = function(t, k, v)
      if k == "Parent" then
        rawset(t, "_parent", v)
        if v and rawget(v, "_children") then table.insert(rawget(v, "_children"), t) end
      else
        rawset(t, k, v)
      end
    end,
  })
  return o
end

local Instance = {}
function Instance.new(class)
  if class == "Part" and not IN_ENGINE then PART_CREATIONS += 1 end
  local o = newInstance(class)
  if class == "Motor6D" then
    o.C0 = BASE_CF
    o.Transform = BASE_CF
  end
  return o
end

local function addPart(model, name, size, pos)
  local p = Instance.new("Part")
  p.Name = name
  p.Size = size
  p.Position = pos
  p.CFrame = makeCF(pos.X, pos.Y, pos.Z)
  p.Anchored = false
  p.Parent = model
  return p
end

local Players = {}
function Players:GetPlayerFromCharacter() return nil end
function Players:GetPlayers() return {} end
function Players:CreateHumanoidModelFromDescription(desc, rigType)
  CAPTURED_DESC = desc
  CAPTURED_RIG = rigType
  IN_ENGINE = true
  local model = Instance.new("Model")
  model.Name = "R6"
  addPart(model, "HumanoidRootPart", vec(2, 2, 1), vec(0, 3, 0))
  addPart(model, "Head", vec(2, 2, 2), vec(0, 4.5, 0))
  addPart(model, "Torso", vec(2, 2, 1), vec(0, 3, 0))
  addPart(model, "Left Arm", vec(1, 2, 1), vec(-1.5, 3, 0))
  addPart(model, "Right Arm", vec(1, 2, 1), vec(1.5, 3, 0))
  addPart(model, "Left Leg", vec(1, 2, 1), vec(-0.5, 1, 0))
  addPart(model, "Right Leg", vec(1, 2, 1), vec(0.5, 1, 0))
  local humanoid = Instance.new("Humanoid")
  humanoid.Name = "Humanoid"
  humanoid.Parent = model
  for _, name in ipairs({ "RootJoint", "Neck", "Left Shoulder", "Right Shoulder", "Left Hip", "Right Hip" }) do
    local joint = Instance.new("Motor6D")
    joint.Name = name
    joint.Parent = model
  end
  IN_ENGINE = false
  return model
end

local RunService = {}
RunService.Heartbeat = {
  Connect = function(self, fn) table.insert(HEARTBEAT, fn); return { Disconnect = function() end } end,
}
local workspace = { Raycast = function() return nil end, FindFirstChild = function() return nil end }
WORKSPACE_REF = workspace
local game = { GetService = function(_, name)
  if name == "Players" then return Players end
  if name == "RunService" then return RunService end
  return {}
end }
workspace.CurrentCamera = nil

local function want(ok, what)
  if not ok then error("BAD " .. what) end
end
local function fireHeartbeat(dt)
  for _, fn in ipairs(HEARTBEAT) do fn(dt) end
end
"""


PEOPLE_SPEC = r"""
local model = People.build({
  id = "shopkeeper", name = "Marlow", role = "shop",
  skin = Color3.fromRGB(232, 196, 168), shirt = Color3.fromRGB(72, 104, 148),
  trousers = Color3.fromRGB(58, 62, 74), shirtId = 6728405745, pantsId = 11199196921,
  lines = { "Good ore buys good gear." },
})
want(model ~= nil, "People.build returns an R6 model")
want(CAPTURED_RIG.Name == "R6", "rig type must be R6")
want(CAPTURED_DESC.Shirt == 6728405745 and CAPTURED_DESC.Pants == 11199196921, "classic ids set on the description")
want(CAPTURED_DESC.HeightScale == 1 and CAPTURED_DESC.BodyTypeScale == 0, "stock R6 scale")
want(PART_CREATIONS == 0, "build must add no welded Part, got " .. tostring(PART_CREATIONS))
want(model:FindFirstChild("NameBoard") == nil and model:FindFirstChild("BubbleBoard") == nil, "no head boards")
local humanoid = model:FindFirstChildOfClass("Humanoid")
want(humanoid.DisplayDistanceType.Name == "None", "no name over the head")
want(humanoid.NameDisplayDistance == 0 and humanoid.HealthDisplayDistance == 0, "name and health distance 0")
want(model:GetAttribute("PersonRig") == "R6", "PersonRig attribute")
model.Parent = { _children = {} }
local root = model:FindFirstChild("HumanoidRootPart")
local shoulder = model:FindFirstChild("Right Shoulder", true)
local transformBefore = shoulder.Transform
local shoulderBefore = shoulder.C0
People.stand(model, CFrame.lookAt(Vector3.new(10, 3, 20), Vector3.new(10, 3, 10)))
want(root.Anchored == true, "stander root anchored")
want(#People.tracked == 1, "stander tracked")
fireHeartbeat(0.1)
want(shoulder.Transform == transformBefore, "idle must not write Transform")
want(shoulder.C0 ~= shoulderBefore, "idle must write joint C0")
local neck = model:FindFirstChild("Neck", true)
want(neck.C0 ~= neck.Transform, "neck moves through C0")

local walker = People.build({
  id = "walker_one", name = "Toby", role = "walk",
  skin = Color3.fromRGB(244, 212, 188), shirt = Color3.fromRGB(198, 84, 72),
  trousers = Color3.fromRGB(78, 68, 56), shirtId = 23784268, pantsId = 5346881935,
  lines = { "Fine day in Wellmouth." },
})
walker.Parent = { _children = {} }
local guard = People.walkLoop(walker, { Vector3.new(0, 3, 0) }, 4.5)
want(guard == nil, "one waypoint must return nil")
local wroot = walker:FindFirstChild("HumanoidRootPart")
local hip = walker:FindFirstChild("Left Hip", true)
local hipBefore = hip.C0
local walkEntry = People.walkLoop(walker, { Vector3.new(0, 3, 0), Vector3.new(10, 3, 0) }, 4.5)
want(walkEntry ~= nil, "two waypoints start a walker")
want(wroot.Anchored == false, "walker root unanchored")
wroot.AssemblyLinearVelocity = vec(5, 0, 0)
fireHeartbeat(0.2)
want(hip.C0 ~= hipBefore, "walker moves legs through C0")
want(hip.Transform == transformBefore, "walker never writes Transform")
want(#MOVES >= 1, "walker calls Humanoid:MoveTo")
want(#People.tracked == 2, "tracked has two models")
print("PASS NPC PASS1 PEOPLE R6")
"""

NPC_SHIM = r"""
local NOW = 10
os = { clock = function() return NOW end }
local Enum = setmetatable({}, { __index = function(t, k)
  local sub = setmetatable({}, { __index = function(s, sk) local v = { Name = sk }; rawset(s, sk, v); return v end })
  rawset(t, k, sub)
  return sub
end })
local SENT = {}
local function signal()
  local s = { handlers = {} }
  function s:Connect(fn) table.insert(self.handlers, fn); return { Disconnect = function() end } end
  function s:Fire(...) for _, fn in ipairs(self.handlers) do fn(...) end end
  return s
end
local function newInstance(class)
  local o = { Name = "", _children = {}, _attrs = {}, Value = "" }
  rawset(o, "_class", class)
  if class == "ProximityPrompt" then o.Triggered = signal() end
  if class == "RemoteEvent" then o.OnServerEvent = signal() end
  function o:IsA(c) return c == class end
  function o:GetChildren() return self._children end
  function o:FindFirstChild(n)
    for _, child in ipairs(self._children) do if child.Name == n then return child end end
    return nil
  end
  function o:FindFirstChildOfClass(c)
    for _, child in ipairs(self._children) do if child:IsA(c) then return child end end
    return nil
  end
  function o:SetAttribute(k, v) self._attrs[k] = v end
  function o:GetAttribute(k) return self._attrs[k] end
  function o:Destroy() end
  setmetatable(o, {
    __index = function(t, k)
      if k == "Parent" then return rawget(t, "_parent") end
      return nil
    end,
    __newindex = function(t, k, v)
      if k == "Parent" then
        rawset(t, "_parent", v)
        if v and rawget(v, "_children") then table.insert(rawget(v, "_children"), t) end
      else rawset(t, k, v) end
    end,
  })
  return o
end
local Instance = { new = newInstance }
local remote = newInstance("RemoteEvent")
remote.Name = "HG_Talk"
function remote:FireClient(player, name, lines)
  table.insert(SENT, { player = player, name = name, lines = lines })
end
local ReplicatedStorage = { FindFirstChild = function(_, name) if name == "HG_Talk" then return remote end return nil end }
local Players = { PlayerRemoving = signal() }
function Players:GetPlayerFromCharacter() return nil end
local DescendantAdded = signal()
local workspace = { _attrs = {} }
function workspace:GetDescendants() return WORKSPACE_MODELS end
function workspace:SetAttribute(k, v) self._attrs[k] = v end
function workspace:GetAttribute(k) return self._attrs[k] end
workspace.DescendantAdded = DescendantAdded
local game = { GetService = function(_, name)
  if name == "Players" then return Players end
  if name == "ReplicatedStorage" then return ReplicatedStorage end
  return {}
end }
local function want(ok, what) if not ok then error("BAD " .. what) end end
local function makeModel(name, personName, displayName)
  local m = newInstance("Model")
  m.Name = name
  m:SetAttribute("PersonName", personName)
  local h = newInstance("Humanoid")
  h.Name = "Humanoid"
  h.DisplayName = displayName
  h.Parent = m
  return m
end
"""

NPC_SPEC = r"""
local marlow = makeModel("Person_shopkeeper", "Marlow", "Marlow")
local girl = makeModel("Girl_miner", "Mica Vale", "Mica Vale")
local folder = newInstance("Folder")
folder.Name = "DeepWellGirls"
girl.Parent = folder
marlow.Parent = {}
WORKSPACE_MODELS = { marlow, girl }
local player = { Name = "Tester" }
local dressed = NpcTalk.start()
want(dressed == 1, "only the townsperson is dressed, got " .. tostring(dressed))
local prompt = marlow:FindFirstChild("HG_TalkPrompt")
want(prompt ~= nil, "talk prompt created")
want(prompt.ObjectText == "Villager", "prompt must be generic, got " .. tostring(prompt.ObjectText))
want(girl:FindFirstChild("HG_TalkPrompt") == nil, "hidden girl must get no prompt")
want(workspace:GetAttribute("HG_TalkPrompts") == 1, "prompt counter")
prompt.Triggered:Fire(player)
want(#SENT == 1, "first press sends lines")
want(SENT[1].name == "Marlow", "box reveals real name, got " .. tostring(SENT[1].name))
want(#SENT[1].lines == 3, "shopkeeper lines")
NOW = 11
remote.OnServerEvent:Fire(player, "closed")
prompt.Triggered:Fire(player)
want(#SENT == 2, "press after manual close reopens")
want(SENT[2].name == "Marlow" and #SENT[2].lines == 3, "reopen sends lines and name")
NOW = 12
prompt.Triggered:Fire(player)
want(#SENT == 3, "second press sends close")
want(#SENT[3].lines == 0, "second press sends an empty list")
want(workspace:GetAttribute("HG_TalkClosed") == 1, "closed counter")
print("PASS NPC PASS1 TALK FLOW")
"""


class NpcPass1Headless(unittest.TestCase):
    def _run(self, shim: str, source: str, spec: str, marker: str, strip_return: str) -> None:
        binary = luau_binary()
        if not binary:
            self.skipTest("no luau binary")
        if source.rstrip().endswith(strip_return):
            source = source.rsplit(strip_return, 1)[0]
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "npc.spec.luau"
            path.write_text(shim + "\n" + source + "\n" + spec, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        self.assertEqual(0, run.returncode, run.stdout + run.stderr)
        self.assertIn(marker, run.stdout)

    def test_people_build_stand_idle_and_walk_in_luau(self) -> None:
        self._run(PEOPLE_SHIM, text(BETA / "server" / "People.luau"), PEOPLE_SPEC,
                  "PASS NPC PASS1 PEOPLE R6", "return People")

    def test_npctalk_flow_and_hidden_girls_in_luau(self) -> None:
        self._run(NPC_SHIM, text(BETA / "server" / "NpcTalk.luau"), NPC_SPEC,
                  "PASS NPC PASS1 TALK FLOW", "return NpcTalk")

    def test_talkbox_manual_close_notifies_server_in_luau(self) -> None:
        from scripts.test import test_map_pass4_round5 as base
        shim = base.SHIM.replace(
            "local talkRemote = { OnClientEvent = signal() }",
            "local talkRemote = { OnClientEvent = signal(), sent = {} }\n"
            "function talkRemote:FireServer(action) table.insert(self.sent, action) end")
        self.assertIn("sent = {}", shim)
        spec = r"""
talkRemote.OnClientEvent:Fire("Marlow", { "Good ore buys good gear." })
want(box.Visible == true, "the talk box opens")
want(who.Text == "MARLOW", "the box shows the revealed name")
TalkBox.hide()
want(talkRemote.sent[#talkRemote.sent] == "closed", "manual close tells the server")
want(box.Visible == false, "the talk box is closed")
print("PASS NPC PASS1 TALKBOX CLOSE")
"""
        self._run(shim, text(BETA / "client" / "TalkBox.luau"), spec,
                  "PASS NPC PASS1 TALKBOX CLOSE", "return TalkBox")


if __name__ == "__main__":
    unittest.main()
