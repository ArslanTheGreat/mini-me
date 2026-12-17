"""Fresh-player first-two-minutes audit.

Walks a brand-new player through every beat the owner listed, starting from a blank Save:
spawn (no fall, no freeze) -> move and sprint -> break the starter rock -> free Wood
Pickaxe in hand -> first reward 250 Shards + 20 Glimmer -> break drops one visible
Tier 1 grade I core -> TAKE adds it and fires the pickup event -> SHOP shows Stone
Pickaxe at "250 Shards + 20 Glimmer" with canBuy true -> buy once -> Stone Pickaxe
in hand and the wallet drops once.

The real Luau sources run headless where the engine is not needed: PhysicalMining,
Guidance, ToolOwn (with real PickaxeLadder/PickaxeTiers), and Shop. Spawn physics and
input wiring are checked from source plus the shared values they read, because the
headless runtime has no Roblox physics or UserInputService.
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
SERVER = SRC / "server"
CLIENT = SRC / "client"
SHARED = SRC / "shared"


def text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def _luau() -> str | None:
    for candidate in (ROOT / ".tools" / "luau", ROOT / ".tools" / "dl" / "luau" / "luau"):
        if candidate.is_file():
            return str(candidate)
    return shutil.which("luau") or shutil.which("luau.exe")


def _run(spec: str) -> str:
    binary = _luau()
    if not binary:
        raise unittest.SkipTest("no luau binary: run bash scripts/setup_tools.sh luau")
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "audit.spec.luau"
        path.write_text(spec, encoding="utf-8")
        run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=120)
    if run.returncode != 0:
        raise AssertionError(run.stdout + run.stderr)
    return run.stdout


# ---------------------------------------------------------------------------
# Small Roblox shim shared by the headless audit specs.
# ---------------------------------------------------------------------------
BASE_SHIM = r'''
local function signal()
    return {
        handlers = {},
        Connect = function(self, fn)
            table.insert(self.handlers, fn)
            return { Disconnect = function() end }
        end,
        Fire = function(self, ...)
            for _, fn in ipairs(self.handlers) do fn(...) end
        end,
    }
end

local InstanceMethods = {}
function InstanceMethods:FindFirstChild(name, recursive)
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
function InstanceMethods:FindFirstChildOfClass(className)
    for _, child in ipairs(self._children) do
        if child.ClassName == className then return child end
    end
    return nil
end
function InstanceMethods:FindFirstChildWhichIsA(className)
    for _, child in ipairs(self._children) do
        if child:IsA(className) then return child end
    end
    return nil
end
function InstanceMethods:FindFirstAncestorOfClass(className)
    local p = self.Parent
    while p do
        if p.ClassName == className then return p end
        p = p.Parent
    end
    return nil
end
function InstanceMethods:GetChildren()
    local out = {}
    for i, child in ipairs(self._children) do out[i] = child end
    return out
end
function InstanceMethods:GetDescendants()
    local out = {}
    local function add(node)
        for _, child in ipairs(node._children) do
            table.insert(out, child)
            add(child)
        end
    end
    add(self)
    return out
end
function InstanceMethods:SetAttribute(k, v) self._attributes[k] = v end
function InstanceMethods:GetAttribute(k) return self._attributes[k] end
function InstanceMethods:IsA(className)
    if self.ClassName == className then return true end
    if className == "BasePart" and (self.ClassName == "Part" or self.ClassName == "MeshPart" or self.ClassName == "WedgePart" or self.ClassName == "SpawnLocation") then return true end
    if className == "Instance" then return true end
    return false
end
function InstanceMethods:Destroy()
    if self.Parent and self.Parent._children then
        for i, child in ipairs(self.Parent._children) do
            if child == self then table.remove(self.Parent._children, i); break end
        end
    end
    rawset(self, "_destroyed", true)
    self.Parent = nil
end
function InstanceMethods:GetPivot()
    local p = self.Position
    return CFrame.new(p.X, p.Y, p.Z)
end
function InstanceMethods:PivotTo(cf)
    self.Position = cf.Position
    self.CFrame = cf
end
function InstanceMethods:GetFullName()
    local names = { self.Name }
    local p = self.Parent
    while p do table.insert(names, 1, p.Name); p = p.Parent end
    return table.concat(names, ".")
end
function InstanceMethods:Play() end
function InstanceMethods:Stop() end
function InstanceMethods:FireClient(player, ...)
    if self.Name == "Pickup" then
        HG.PICKUPS = (HG.PICKUPS or 0) + 1
        HG.PICKUP_ARGS = { ... }
    else
        HG.IMPACT = (HG.IMPACT or 0) + 1
    end
end
function InstanceMethods:FireAllClients(...)
    if self.Name == "CorePop" then
        HG.COREPOP = (HG.COREPOP or 0) + 1
    end
end
function InstanceMethods:FireServer(...) end
function InstanceMethods:WaitForChild(name, timeout)
    local found = self:FindFirstChild(name)
    if found then return found end
    error("no child " .. tostring(name))
end
function InstanceMethods:UnequipTools()
    for _, child in ipairs(self._children) do
        if child:IsA("Tool") then
            child.Parent = self.Parent._bag
            if child.Unequipped then child.Unequipped:Fire() end
        end
    end
end
function InstanceMethods:EquipTool(tool)
    if tool then
        tool.Parent = self.Parent
        if tool.Equipped then tool.Equipped:Fire() end
    end
end

local function newInstance(className)
    local self = {
        ClassName = className,
        Name = "",
        _children = {},
        _attributes = {},
        _props = {},
        Position = Vector3.new(0, 0, 0),
        Size = Vector3.new(1, 1, 1),
        Transparency = 0,
        CFrame = CFrame.new(0, 0, 0),
    }
    setmetatable(self, {
        __index = function(t, k)
            if k == "OnServerEvent" or k == "OnClientEvent" or k == "Triggered" or k == "Touched"
                or k == "Equipped" or k == "Unequipped" or k == "Activated" or k == "ChildAdded"
                or k == "ChildRemoved" or k == "Died" or k == "Changed" then
                local s = signal()
                rawset(t, k, s)
                return s
            end
            local props = rawget(t, "_props")
            if props and props[k] ~= nil then return props[k] end
            local method = InstanceMethods[k]
            if method then return method end
            return nil
        end,
        __newindex = function(t, k, v)
            local props = rawget(t, "_props")
            if not props then props = {}; rawset(t, "_props", props) end
            if k == "Parent" then
                local old = props.Parent
                if old then
                    for i, child in ipairs(old._children) do
                        if child == t then table.remove(old._children, i); break end
                    end
                end
                props.Parent = v
                if v and rawget(v, "_children") then table.insert(rawget(v, "_children"), t) end
            elseif k == "Name" or k == "ClassName" then
                rawset(t, k, v)
            else
                props[k] = v
            end
        end,
    })
    return self
end
Instance = { new = newInstance }

local Vector3Methods = {}
Vector3Methods.__index = function(v, k)
    if k == "Magnitude" then return math.sqrt(v.X * v.X + v.Y * v.Y + v.Z * v.Z) end
    if k == "Unit" then
        local m = math.sqrt(v.X * v.X + v.Y * v.Y + v.Z * v.Z)
        if m < 1e-9 then return Vector3.new(0, 0, 0) end
        return Vector3.new(v.X / m, v.Y / m, v.Z / m)
    end
    return Vector3Methods[k]
end
Vector3Methods.__sub = function(a, b) return Vector3.new(a.X - b.X, a.Y - b.Y, a.Z - b.Z) end
Vector3Methods.__add = function(a, b) return Vector3.new(a.X + b.X, a.Y + b.Y, a.Z + b.Z) end
Vector3Methods.__mul = function(a, b)
    if type(a) == "number" then return Vector3.new(a * b.X, a * b.Y, a * b.Z) end
    if type(b) == "number" then return Vector3.new(a.X * b, a.Y * b, a.Z * b) end
    return Vector3.new(a.X * b.X, a.Y * b.Y, a.Z * b.Z)
end
Vector3Methods.Dot = function(a, b) return a.X * b.X + a.Y * b.Y + a.Z * b.Z end
Vector3 = {}
function Vector3.new(x, y, z) return setmetatable({ X = x or 0, Y = y or 0, Z = z or 0, __type = "Vector3" }, Vector3Methods) end
Vector3.zero = Vector3.new(0, 0, 0)

local CFMethods = {}
CFMethods.__index = function(cf, k)
    if k == "Position" then return cf.Position end
    if k == "LookVector" then return Vector3.new(1, 0, 0) end
    return CFMethods[k]
end
CFMethods.__mul = function(a, b)
    if b and b.Position then return CFrame.new(a.Position + b.Position) end
    return a
end
CFMethods.__add = function(a, b)
    if b and b.Position then return CFrame.new(a.Position + b.Position) end
    return a
end
CFrame = {}
function CFrame.new(x, y, z)
    local pos
    if type(x) == "table" and x.X then pos = Vector3.new(x.X, x.Y, x.Z) else pos = Vector3.new(x or 0, y or 0, z or 0) end
    return setmetatable({ Position = pos, __type = "CFrame" }, CFMethods)
end
function CFrame.lookAt(a, b) return CFrame.new(a) end
function CFrame.Angles(x, y, z) return CFrame.new(0, 0, 0) end

local ColorMethods = {}
ColorMethods.Lerp = function(c) return c end
Color3 = {}
function Color3.fromRGB(r, g, b)
    return setmetatable({ R = (r or 0) / 255, G = (g or 0) / 255, B = (b or 0) / 255, __type = "Color3" }, ColorMethods)
end
function Color3.new(r, g, b)
    return setmetatable({ R = r or 0, G = g or 0, B = b or 0, __type = "Color3" }, ColorMethods)
end

local enumProxy = setmetatable({}, { __index = function(_, key) return key end })
Enum = setmetatable({}, { __index = function() return enumProxy end })

HG = { CLOCK = 0, IMPACT = 0, COREPOP = 0, PICKUPS = 0 }
TweenInfo = { new = function() return {} end }
TweenService = { Create = function()
    local tw = {}
    tw.Play = function() end
    tw.Cancel = function() end
    return tw
end }
task = {
    delay = function(t, fn) if fn and (t or 0) <= 1 then fn() end end,
    wait = function() end,
    spawn = function(fn) if fn then fn() end end,
    defer = function(fn) if fn then fn() end end,
}
os = {
    clock = function() return HG.CLOCK end,
    time = function() return 0 end,
}
typeof = function(v)
    if type(v) == "table" then
        local t = rawget(v, "__type")
        if t then return t end
    end
    return type(v)
end
'''

PLAYER_HELPERS = r'''
local function makePlayer(name, pick)
    local root = newInstance("Part")
    root.Name = "HumanoidRootPart"
    root.Position = Vector3.new(4000, 3.5, 812)
    root.CFrame = CFrame.new(4000, 3.5, 812)
    root.AssemblyLinearVelocity = Vector3.new(0, 0, 0)
    local character = newInstance("Model")
    character.Name = "Character"
    root.Parent = character
    local humanoid = newInstance("Humanoid")
    humanoid.Name = "Humanoid"
    humanoid.Parent = character
    local tool = newInstance("Tool")
    tool.Name = "Wood Pickaxe"
    tool:SetAttribute("ToolId", "pickaxe")
    tool:SetAttribute("Tier", "wood")
    local handle = newInstance("Part")
    handle.Name = "Handle"
    handle.Parent = tool
    tool.Parent = character
    local p = {
        Name = name,
        UserId = 1,
        Character = character,
        _attributes = {},
    }
    if pick ~= nil then p._attributes.BETA_Pick = pick end
    function p:SetAttribute(k, v) self._attributes[k] = v end
    function p:GetAttribute(k) return self._attributes[k] end
    return p
end
'''


# ---------------------------------------------------------------------------
# Step 3-5: starter rock -> free Wood Pickaxe -> 5 + 250 Shards / 20 Glimmer
# -> one loose fixed Tier 1 grade I core -> TAKE adds it and fires Pickup.
# ---------------------------------------------------------------------------
PHYS_SETUP = r'''
local ReplicatedStorage = newInstance("ReplicatedStorage")
local Workspace = newInstance("Workspace")
function Workspace:GetServerTimeNow() return 2 end
workspace = Workspace

local remotes = newInstance("Folder")
remotes.Name = "MineLifeRemotes"
for _, name in ipairs({ "Swing", "Impact", "Pickup", "CorePop" }) do
    local ev = newInstance("RemoteEvent")
    ev.Name = name
    ev.Parent = remotes
end
remotes.Parent = ReplicatedStorage

local Players = { GetPlayerFromCharacter = function(_, ch) return HG.PLAYER end, PlayerRemoving = signal() }
HG.SERVICES = {
    ReplicatedStorage = ReplicatedStorage,
    TweenService = TweenService,
    Players = Players,
    ServerStorage = newInstance("ServerStorage"),
    CollectionService = {
        AddTag = function(_, inst, tag)
            inst._tags = inst._tags or {}
            inst._tags[tag] = true
        end,
        GetTagged = function(_, tag)
            local out = {}
            if HG.CORES then
                for _, core in ipairs(HG.CORES) do
                    if core.Name == "GemCore" then
                        table.insert(out, core)
                    end
                end
            end
            return out
        end,
        GetInstanceAddedSignal = function() return { Connect = function() end } end,
        GetInstanceRemovedSignal = function() return { Connect = function() end } end,
    },
}
game = { GetService = function(_, name) return HG.SERVICES[name] end }
script = {
    Parent = {
        WaitForChild = function(_, name) error("no sibling " .. tostring(name)) end,
        FindFirstChild = function() return nil end,
    },
}

HG.SHARDS = 0
HG.GLIMMER = 0
HG.CORES = {}
HG.SEAM_BROKE = 0
HG.CORE_TAKEN = 0

HG.SIBLINGS = {
    Save = { toast = function(player, line)
        HG.TOAST = line
        player:SetAttribute("BETA_Toast", line)
    end },
    MiningService = {
        _hit = function(player, seam, quiet)
            HG.HIT_QUIET = quiet
        end,
        addCores = function(who, row)
            table.insert(HG.CORES, row)
            return #HG.CORES
        end,
    },
    DeepWell = { addDust = function(player, amount)
        HG.SHARDS += amount
        player:SetAttribute("W_Shards", HG.SHARDS)
        return HG.SHARDS
    end },
    VillageCavern = { DUST_BY_TIER = { timber = 5, village = 5, dark = 5, vault = 5, tutorial = 5 } },
    GirlGear = { dustOnHit = function() return 0 end, dropFromSeam = function() end },
    Guidance = {
        seamBroke = function(player, tier)
            HG.SEAM_BROKE += 1
            HG.SHARDS += 250
            HG.GLIMMER += 20
            player:SetAttribute("W_Shards", HG.SHARDS)
            player:SetAttribute("W_Glimmer", HG.GLIMMER)
        end,
        coreTaken = function(player)
            HG.CORE_TAKEN += 1
        end,
    },
}

local nodes = newInstance("Folder")
nodes.Name = "BETA_Nodes"
nodes.Parent = Workspace
local rock = newInstance("Model")
rock.Name = "StarterRock"
rock.Position = Vector3.new(4006, 2, 812)
rock.CFrame = CFrame.new(4006, 2, 812)
rock:SetAttribute("Grade", "I")
rock:SetAttribute("GradeName", "I")
rock.Parent = nodes
local body = newInstance("Part")
body.Name = "Body"
body.Position = Vector3.new(4006, 2, 812)
body.Size = Vector3.new(4, 4, 4)
body.Parent = rock
rock.PrimaryPart = body

local player = makePlayer("FreshPlayer", 1)
HG.PLAYER = player
HG.FOLDERS = { nodes }
'''

PHYS_ASSERT = r'''
local Mining = Harness
local aim = Vector3.new(1, 0, 0)
local bad = 0
local function want(ok, what)
    if not ok then bad += 1; print("BAD " .. what) end
end

want(Mining.ensureStarterRock() == true, "ensureStarterRock registers the preplaced rock")
want(rock:GetAttribute("SeamTier") == "tutorial", "starter rock tier is tutorial")
want(rock:GetAttribute("Hits") == 3, "starter rock takes 3 hits")
want(rock:GetAttribute("Pick") == 1, "starter rock needs only pick 1")

local hits = {}
for i = 1, 3 do
    HG.CLOCK = i * 2
    local ok, why = Mining.strike(player, aim)
    want(ok == true, "starter strike " .. i .. " landed: " .. tostring(why))
    hits[i] = rock:GetAttribute("MineStr")
end
want(hits[1] == 1 and hits[2] == 2 and hits[3] == 3, "starter rock hits 1,2,3")
want(HG.HIT_QUIET == true, "physical break calls MiningService._hit quiet=true")
want(#HG.CORES == 0, "break adds no hidden core to the bag, got " .. tostring(#HG.CORES))
want(HG.SHARDS == 255, "break pays 5 Shards + 250 guide Shards = 255, got " .. tostring(HG.SHARDS))
want(HG.GLIMMER == 20, "guide pays 20 Glimmer, got " .. tostring(HG.GLIMMER))
want(HG.SEAM_BROKE == 1, "Guidance.seamBroke called once")
want(player:GetAttribute("BETA_Pick") == 1, "starter rock keeps pick at 1")

local core = nil
for _, d in ipairs(Workspace:GetDescendants()) do
    if d.Name == "GemCore" and d.ClassName == "Part" then core = d end
end
want(core ~= nil, "one loose GemCore spawned")
if core then
    local take = core:FindFirstChild("TakePrompt")
    local cut = core:FindFirstChild("CutPrompt")
    want(take ~= nil, "loose core has TakePrompt")
    want(cut == nil, "tutorial core has no CutPrompt")
    want(core:GetAttribute("Grade") == 1 and core:GetAttribute("GradeName") == "I",
        "starter core is fixed Tier 1 grade I, got " .. tostring(core:GetAttribute("GradeName")))
    want(HG.TOAST and string.find(HG.TOAST, "Tier 1 core %(I%)") ~= nil,
        "toast names the fixed starter core: " .. tostring(HG.TOAST))
    want(HG.COREPOP == 1, "CorePop fired once")
    if take then
        take.Triggered:Fire(player)
        want(#HG.CORES == 1, "TAKE adds exactly one core, got " .. tostring(#HG.CORES))
        local row = HG.CORES[1]
        want(row and row.tier == 1 and row.gradeName == "I" and row.fromKind == "tier1",
            "taken core is Tier 1 (I), got " .. tostring(row and row.label))
        want(HG.CORE_TAKEN == 1, "Guidance.coreTaken called once")
        want(HG.PICKUPS == 1, "Pickup remote fired once for the client")
        want(HG.PICKUP_ARGS and HG.PICKUP_ARGS[2] == "tutorial",
            "Pickup remote carries rank and tier, got " .. tostring(HG.PICKUP_ARGS and HG.PICKUP_ARGS[2]))
        want(core.Parent == nil, "taken loose core is removed")
        want(player:GetAttribute("BETA_Toast") == "Took Tier 1 core (I), 1 cores in the bag",
            "take toast: " .. tostring(player:GetAttribute("BETA_Toast")))
    end
end
want(HG.SHARDS == 255 and HG.GLIMMER == 20, "final starter wallet is 255 Shards + 20 Glimmer")
print(string.format("AUDIT_STARTER shards=%d glimmer=%d cores=%d pickups=%d quiet=%s",
    HG.SHARDS, HG.GLIMMER, #HG.CORES, HG.PICKUPS, tostring(HG.HIT_QUIET)))
print("BAD=" .. tostring(bad))
if bad > 0 then error("starter rock audit failed") end
'''


def _phys_spec() -> str:
    harness = text(SERVER / "PhysicalMining.luau")
    harness = harness.replace(
        'require(game:GetService("ReplicatedStorage"):WaitForChild("Shared"):WaitForChild("Config"))',
        "ConfigMod")
    harness = harness.replace(
        'require(game:GetService("ReplicatedStorage"):WaitForChild("Shared"):WaitForChild("GradeLabel"))',
        "GradeLabelMod")
    harness = harness.replace(
        'require(game:GetService("ReplicatedStorage"):WaitForChild("Shared"):WaitForChild("Seams"))',
        "SeamsMod")
    harness = harness.replace(
        'require(game:GetService("ReplicatedStorage"):WaitForChild("Shared"):WaitForChild("Mining"))',
        "MiningMod")
    harness = harness.replace(
        'require(game:GetService("ReplicatedStorage"):WaitForChild("Shared"):WaitForChild("PickaxeLadder"))',
        "PickaxeLadderMod")
    harness = harness.replace(
        'require(game:GetService("ReplicatedStorage"):WaitForChild("Shared"):WaitForChild("PickaxeHit"))',
        "PickaxeHitMod")
    # Force the highest tier and grade roll: tutorial must override both to Tier 1, grade I.
    harness = harness.replace(
        "SharedMining.makeCore(kind, math.random(), math.random())",
        "SharedMining.makeCore(kind, 0.99, 0.99)")
    start = harness.index("local function sibling(name: string)")
    end = harness.index("PhysicalMining.sibling = sibling")
    harness = harness[:start] + "local function sibling(name: string)\n\treturn HG.SIBLINGS[name]\nend\n\n" + harness[end:]
    ladder = text(SHARED / "PickaxeLadder.luau")
    config = text(SHARED / "Config.luau").replace(
        "local PickaxeLadder = require(script.Parent.PickaxeLadder)",
        "local PickaxeLadder = PickaxeLadderMod")
    shared_mining = text(SHARED / "Mining.luau").replace(
        "local Config = require(script.Parent.Config)",
        "local Config = ConfigMod")
    clip = text(SHARED / "PickaxeClip.luau")
    hit = text(SHARED / "PickaxeHit.luau").replace(
        'local PickaxeClip = require(script.Parent:WaitForChild("PickaxeClip"))',
        "local PickaxeClip = PickaxeClipMod")
    modules = '''
local SeamsMod = (function()
    local Seams = {}
    function Seams.folders() return HG.FOLDERS end
    function Seams.closestOnBox(box, size, at)
        local c = box.Position
        local x = math.clamp(at.X, c.X - size.X / 2, c.X + size.X / 2)
        local y = math.clamp(at.Y, c.Y - size.Y / 2, c.Y + size.Y / 2)
        local z = math.clamp(at.Z, c.Z - size.Z / 2, c.Z + size.Z / 2)
        return Vector3.new(x, y, z)
    end
    return Seams
end)()
local GradeLabelMod = {
    number = function(v)
        if v == "I" then return 1 elseif v == "II" then return 2 elseif v == "III" then return 3 elseif v == "IV" then return 4 elseif v == "V" then return 5 end
        return tonumber(v) or 1
    end,
    of = function(n)
        return ({ "I", "II", "III", "IV", "V" })[n] or tostring(n)
    end,
}
local PickaxeLadderMod = (function()
''' + ladder + '''
end)()
local ConfigMod = (function()
''' + config + '''
end)()
local MiningMod = (function()
''' + shared_mining + '''
end)()
local PickaxeClipMod = (function()
''' + clip + '''
end)()
local PickaxeHitMod = (function()
''' + hit + '''
end)()
local Harness = (function()
''' + harness + '''
end)()
'''
    return BASE_SHIM + "\n" + PLAYER_HELPERS + "\n" + PHYS_SETUP + "\n" + modules + "\n" + PHYS_ASSERT


class StarterRockAuditTest(unittest.TestCase):
    def test_starter_rock_pays_first_reward_and_one_fixed_core(self) -> None:
        output = _run(_phys_spec())
        self.assertIn("AUDIT_STARTER shards=255 glimmer=20 cores=1 pickups=1 quiet=true", output)
        self.assertIn("BAD=0", output)

    def test_mining_service_quiet_hit_does_not_add_a_hidden_core(self) -> None:
        mining_service = text(SERVER / "MiningService.luau")
        mining = text(SERVER / "PhysicalMining.luau")
        self.assertIn("local function reward(player, model, quiet)", mining_service)
        quiet_at = mining_service.index("if quiet then")
        add_at = mining_service.index("MiningService.addCores(player, core)", quiet_at)
        self.assertLess(quiet_at, add_at, "quiet hit must return before MiningService.addCores")
        self.assertIn("local function onPrompt(player, model, quiet)", mining_service)
        self.assertIn("reward(player, model, quiet)", mining_service)
        self.assertIn("function MiningService._hit(player, model, quiet)", mining_service)
        self.assertIn("onPrompt(player, model, quiet)", mining_service)
        self.assertIn("MiningService._hit(player, seam, true)", mining)
        take_at = mining.index("takePrompt.Triggered:Connect")
        pickup_at = mining.index("pickup:FireClient(who, rank, tier)", take_at)
        destroy_at = mining.index("core:Destroy()", pickup_at)
        self.assertLess(pickup_at, destroy_at, "TAKE fires the client Pickup event before removing the core")


# ---------------------------------------------------------------------------
# Step 4 reward / guide chain: 5 + 250 Shards, 20 Glimmer, TAKE, CUT, BUY.
# ---------------------------------------------------------------------------
GUIDE_LOAD_SHIM = r'''
Vector3 = {}
function Vector3.new(x, y, z)
    return setmetatable({ X = x or 0, Y = y or 0, Z = z or 0, __type = "Vector3" }, {})
end
workspace = { FindFirstChild = function() return nil end }
game = { GetService = function() return { GetPlayers = function() return {} end } end }
script = { Parent = { WaitForChild = function() error("no sibling in this headless run") end } }
'''

GUIDE_SPEC = r'''
HG = {}
HG.SHARDS = 5 -- the starter rock break pays 5 Shards before the guide reward
HG.GLIMMER = 0
HG.DEEPWELL = {
    addDust = function(p, amount)
        HG.SHARDS += amount
        p:SetAttribute("W_Shards", HG.SHARDS)
        return HG.SHARDS
    end,
}
HG.WALLET = {
    add = function(p, kind, amount, source)
        if kind == "glimmer" then HG.GLIMMER += amount end
        p:SetAttribute("W_Glimmer", HG.GLIMMER)
        return true, HG.GLIMMER
    end,
}

local attributes = {}
local player = { Name = "FreshPlayer", UserId = 1 }
function player:GetAttribute(name) return attributes[name] end
function player:SetAttribute(name, value) attributes[name] = value end

local function want(ok, what)
    if not ok then error("BAD " .. what) end
end

Guidance.seamBroke(player, "tutorial")
want(HG.SHARDS == 255, "first reward: 5 + 250 = 255 Shards, got " .. tostring(HG.SHARDS))
want(HG.GLIMMER == 20, "first reward: 20 Glimmer, got " .. tostring(HG.GLIMMER))
want(attributes.Q_Step == 2, "rock advances guide to step 2")
want(attributes.Q_Title == "TAKE THE CORE", "step 2 title: " .. tostring(attributes.Q_Title))
want(attributes.Q_State == "offer", "step 2 shown, not auto-accepted")

want(Guidance.coreTaken(player) == true, "TAKE advances the guide")
want(attributes.Q_Step == 3 and attributes.Q_Title == "CUT THE CORE", "step 3 CUT")
want(HG.SHARDS == 255 and HG.GLIMMER == 20, "TAKE pays nothing extra")

want(Guidance.coreCut(player) == true, "CUT advances the guide")
want(attributes.Q_Step == 4 and attributes.Q_Title == "BUY THE STONE PICKAXE", "step 4 BUY")
want(HG.SHARDS == 255 and HG.GLIMMER == 20, "CUT pays nothing extra")
print(string.format("AUDIT_GUIDE shards=%d glimmer=%d step=%s title=%s",
    HG.SHARDS, HG.GLIMMER, tostring(attributes.Q_Step), tostring(attributes.Q_Title)))
'''


def _guide_spec() -> str:
    guidance = text(SERVER / "Guidance.luau")
    guidance = guidance.replace('return require(script.Parent:WaitForChild("DeepWell"))', "return HG.DEEPWELL")
    guidance = guidance.replace('return require(script.Parent:WaitForChild("Wallet"))', "return HG.WALLET")
    if guidance.rstrip().endswith("return Guidance"):
        guidance = guidance.rsplit("return Guidance", 1)[0]
    return BASE_SHIM + "\n" + GUIDE_LOAD_SHIM + "\n" + guidance + "\n" + GUIDE_SPEC


class GuidanceRewardAuditTest(unittest.TestCase):
    def test_first_reward_and_guide_step_chain(self) -> None:
        output = _run(_guide_spec())
        self.assertIn("AUDIT_GUIDE shards=255 glimmer=20 step=4 title=BUY THE STONE PICKAXE", output)


# ---------------------------------------------------------------------------
# Step 2/5/7 tool ownership: Wood Pickaxe in hand from nothing (existing or late
# joiner), then Stone Pickaxe in hand after BETA_Pick becomes 2.
# ---------------------------------------------------------------------------
TOOL_SETUP = r'''
local ReplicatedStorage = newInstance("ReplicatedStorage")
local ServerStorage = newInstance("ServerStorage")
local StarterPack = newInstance("StarterPack")
local Workspace = newInstance("Workspace")
HG = { GRIPS = 0, BUILT = 0, MODULES = {} }
HG.SERVICES = { ReplicatedStorage = ReplicatedStorage, ServerStorage = ServerStorage, StarterPack = StarterPack }
game = { GetService = function(_, name) return HG.SERVICES[name] end }
workspace = Workspace

local Players = {
    _players = {},
    GetPlayers = function(self) return self._players end,
    PlayerAdded = signal(),
    PlayerRemoving = signal(),
}
HG.PLAYERS = Players

local function makeAuditPlayer(name, pick)
    local p = {
        Name = name,
        UserId = 1,
        Character = nil,
        _attributes = {},
        _signals = {},
        CharacterAdded = signal(),
        Parent = Workspace,
    }
    local bag = newInstance("Backpack")
    local char = newInstance("Model")
    char.Name = "Character"
    local hum = newInstance("Humanoid")
    hum.Name = "Humanoid"
    hum.Parent = char
    char._bag = bag
    hum._bag = bag
    p._bag = bag
    bag.Parent = p
    p.Character = char
    if pick ~= nil then p._attributes.BETA_Pick = pick end
    function p:SetAttribute(k, v)
        local old = self._attributes[k]
        self._attributes[k] = v
        if old ~= v and self._signals[k] then self._signals[k]:Fire(v) end
    end
    function p:GetAttribute(k) return self._attributes[k] end
    function p:GetAttributeChangedSignal(k)
        if not self._signals[k] then self._signals[k] = signal() end
        return self._signals[k]
    end
    function p:FindFirstChildOfClass(className)
        if className == "Backpack" then return self._bag end
        return nil
    end
    return p, char, bag
end

local existing, char, bag = makeAuditPlayer("Existing", 1)
Players._players = { existing }
HG.modulesReady = false
local function want(ok, what)
    if not ok then error("BAD " .. what) end
end
'''

TOOL_ASSERT = r'''
local ToolOwn = Harness
ToolOwn.start()

local existingWood = char:FindFirstChild("Wood Pickaxe")
want(existingWood ~= nil, "existing character gets the free Wood Pickaxe in hand")
want(existingWood and existingWood:GetAttribute("ToolId") == "pickaxe", "free tool is the pickaxe")
want(existingWood and existingWood:GetAttribute("Tier") == "wood", "free tool is the wood tier")
want(existingWood and existingWood:GetAttribute("Gripped") == true, "wood pickaxe is gripped")
want(toolIn(bag, "Wood Pickaxe") == nil, "Wood Pickaxe is not left in the Backpack")
want(toolIn(char, "Wood Pickaxe") ~= nil, "Wood Pickaxe is held in the Character")

local joiner, jchar, jbag = makeAuditPlayer("Joiner", nil)
Players._players = { existing, joiner }
Players.PlayerAdded:Fire(joiner)
want(toolIn(jchar, "Wood Pickaxe") == nil, "no pickaxe before BETA_Pick arrives")
joiner:SetAttribute("BETA_Pick", 1)
local joinerWood = jchar:FindFirstChild("Wood Pickaxe")
want(joinerWood ~= nil, "late BETA_Pick=1 puts the free Wood Pickaxe in the joiner's hand")
want(toolIn(jbag, "Wood Pickaxe") == nil, "joiner's Wood Pickaxe is not left in the Backpack")
want(ToolOwn.equipped(joiner, "pickaxe") ~= nil, "equipped() finds the joiner's pickaxe")

existing:SetAttribute("BETA_Pick", 2)
local stone = char:FindFirstChild("Stone Pickaxe")
want(stone ~= nil, "BETA_Pick=2 puts the Stone Pickaxe in hand")
want(stone and stone:GetAttribute("ToolId") == "pickaxe" and stone:GetAttribute("Tier") == "stone",
    "upgraded tool is pickaxe with stone tier")
local equipped = ToolOwn.equipped(existing, "pickaxe")
want(equipped ~= nil and equipped.Name == "Stone Pickaxe", "equipped tool name is Stone Pickaxe")
local retired = ServerStorage:FindFirstChild("HG_ToolRetired")
local retiredWood = false
if retired then
    for _, child in ipairs(retired:GetChildren()) do
        if child:GetAttribute("ToolId") == "pickaxe" and child.Name:find("_retired_") then retiredWood = true end
    end
end
want(retiredWood, "old Wood Pickaxe is retired, not deleted")
print(string.format("AUDIT_TOOL existing=%s joiner=%s stone=%s retired=%s built=%d",
    tostring(existingWood ~= nil and "wood" or "?"),
    tostring(joinerWood ~= nil),
    tostring(equipped and equipped.Name or "none"), tostring(retiredWood), HG.BUILT))
'''


def _tool_spec() -> str:
    ladder = text(SHARED / "PickaxeLadder.luau")
    tiers = text(SHARED / "PickaxeTiers.luau").replace(
        'local Ladder = require(script.Parent:WaitForChild("PickaxeLadder"))',
        "local Ladder = PickaxeLadderMod")
    tool = text(SERVER / "ToolOwn.luau")
    tool = tool.replace(
        'local Tools = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Tools"))',
        "local Tools = HG.MODULES.Tools")
    tool = tool.replace(
        'local Pickaxe = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Pickaxe"))',
        "local Pickaxe = HG.MODULES.Pickaxe")
    tool = tool.replace(
        'local PickaxeTiers = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("PickaxeTiers"))',
        "local PickaxeTiers = HG.MODULES.PickaxeTiers")
    tool = tool.replace('local Players = game:GetService("Players")', "local Players = HG.PLAYERS")
    modules = '''
local PickaxeLadderMod = (function()
''' + ladder + '''
end)()
local PickaxeTiersMod = (function()
''' + tiers + '''
end)()
HG.MODULES.PickaxeTiers = PickaxeTiersMod
HG.MODULES.Tools = {
    IDS = { "pickaxe", "sack", "lantern", "spyglass", "shield", "bandage" },
    build = function(id, tier)
        HG.BUILT += 1
        local t = newInstance("Tool")
        if id == "pickaxe" then
            local row = PickaxeTiersMod.byKey(tier) or PickaxeTiersMod.forPick(1)
            t.Name = row.name
        else
            t.Name = "HG_Tool_" .. id
        end
        t:SetAttribute("ToolId", id)
        t:SetAttribute("Tier", tier)
        return t
    end,
}
HG.MODULES.Pickaxe = {
    tierFor = function(pick)
        local n = tonumber(pick)
        if not n or n < 1 then return nil end
        return PickaxeTiersMod.forPick(n).key
    end,
    grip = function(tool, character)
        HG.GRIPS += 1
        if tool then tool:SetAttribute("Gripped", true) end
    end,
    ungrip = function(tool, character)
        HG.UNGRIPS = (HG.UNGRIPS or 0) + 1
        if tool then tool:SetAttribute("Gripped", false) end
    end,
    fit = function(tool) end,
}
local function toolIn(holder, name)
    for _, child in ipairs(holder:GetChildren()) do
        if child:IsA("Tool") and (not name or child.Name == name) then return child end
    end
    return nil
end
local Harness = (function()
''' + tool + '''
end)()
'''
    return BASE_SHIM + "\n" + TOOL_SETUP + "\n" + modules + "\n" + TOOL_ASSERT


class ToolOwnAuditTest(unittest.TestCase):
    def test_free_wood_pickaxe_and_stone_upgrade_in_hand(self) -> None:
        output = _run(_tool_spec())
        self.assertIn("AUDIT_TOOL existing=wood joiner=true stone=Stone Pickaxe retired=true", output)


# ---------------------------------------------------------------------------
# Step 6-7 shop: Stone Pickaxe row is 250 Shards + 20 Glimmer, canBuy true,
# one buy deducts once and moves pick to Stone.
# ---------------------------------------------------------------------------
SHOP_SETUP = r'''
local ReplicatedStorage = { WaitForChild = function() return ReplicatedStorage end, FindFirstChild = function() return nil end }
game = { GetService = function() return ReplicatedStorage end }
script = { Parent = { WaitForChild = function() error("unused") end } }

HG = {}
HG.WALLET_SHARDS = 0
HG.WALLET_GLIMMER = 0
HG.PICK = 1
HG.BUY_CALLS = 0
HG.SHARD_SPENDS = 0
HG.GLIMMER_SPENDS = 0

local function stateFor(pick)
    local row = HG.LADDER.row(pick + 1)
    return {
        pick = pick,
        owned = {},
        items = {
            { id = "pick_up", name = row.name, short = "PICK", price = row.price, glimmer = row.glimmer,
              note = "Needs " .. row.glimmer .. " Glimmer. Blade changes in hand.", use = "Equip" },
            { id = "core_polish", name = "Core polish", price = 10, glimmer = 0 },
        },
    }
end

HG.OUTFITTERS = {
    state = function(p) return stateFor(HG.PICK) end,
    request = function(p, id, action)
        HG.BUY_CALLS += 1
        HG.BUY_ARGS = { id, action }
        if id ~= "pick_up" then return { ok = false, line = "unknown item" } end
        local row = HG.LADDER.row(HG.PICK + 1)
        if HG.WALLET_SHARDS < row.price then return { ok = false, line = "Not enough Shards" } end
        if HG.WALLET_GLIMMER < row.glimmer then return { ok = false, line = "Not enough Glimmer" } end
        -- Mirrors the live Outfitters.request pick_up branch: one Shard spend, one Glimmer spend.
        HG.WALLET_SHARDS -= row.price
        HG.SHARD_SPENDS += 1
        HG.WALLET_GLIMMER -= row.glimmer
        HG.GLIMMER_SPENDS += 1
        HG.PICK += 1
        local data = stateFor(HG.PICK)
        data.ok = true
        data.line = "bought " .. row.name
        data.pickAfter = HG.PICK
        return data
    end,
}
HG.GROWTH = {
    upgrade = function(profile, id) return false, "not used" end,
    screen = function(profile) return { held = 0, gemkin = {} } end,
}
HG.WALLET = {
    balance = function(p, kind)
        if kind == "glimmer" then return HG.WALLET_GLIMMER end
        return HG.WALLET_SHARDS
    end,
}
'''

SHOP_ASSERT = r'''
HG.LADDER = PickaxeLadderMod
local attributes = {}
local player = { Name = "FreshPlayer", UserId = 1 }
function player:GetAttribute(name) return attributes[name] end
function player:SetAttribute(name, value) attributes[name] = value end

local function want(ok, what)
    if not ok then error("BAD " .. what) end
end
local function findItem(state)
    for _, item in ipairs(state.items or {}) do
        if item.id == "pick_up" then return item end
    end
end

local s0 = Shop.state(player)
local row0 = findItem(s0)
want(row0 ~= nil, "pick_up row exists")
want(row0.name == "Stone Pickaxe", "row name Stone Pickaxe, got " .. tostring(row0.name))
want(row0.price == 250 and row0.glimmer == 20, "row is 250 Shards + 20 Glimmer")
want(row0.canBuy == false, "fresh 0/0 cannot buy")

HG.WALLET_SHARDS = 255
HG.WALLET_GLIMMER = 20
local row1 = findItem(Shop.state(player))
want(row1.price == 250 and row1.glimmer == 20, "reward shop row is 250 + 20")
want(row1.canBuy == true, "255 Shards + 20 Glimmer can buy the Stone Pickaxe")
local textRow = tostring(row1.price) .. " Shards + " .. tostring(row1.glimmer) .. " Glimmer"
want(textRow == "250 Shards + 20 Glimmer", "panel text contract: " .. textRow)

HG.WALLET_SHARDS = 250; HG.WALLET_GLIMMER = 20
want(findItem(Shop.state(player)).canBuy == true, "exact 250/20 can buy")
HG.WALLET_SHARDS = 249; HG.WALLET_GLIMMER = 20
want(findItem(Shop.state(player)).canBuy == false, "249 Shards cannot buy")
HG.WALLET_SHARDS = 255; HG.WALLET_GLIMMER = 19
want(findItem(Shop.state(player)).canBuy == false, "19 Glimmer cannot buy")

HG.WALLET_SHARDS = 255
HG.WALLET_GLIMMER = 20
local result = Shop.buy(player, "pick_up", "buy")
want(result.ok == true, "buy returns ok=true")
want(HG.PICK == 2 and result.pickAfter == 2, "pick is 2 after buying")
want(HG.WALLET_SHARDS == 5, "Shards drop once: 255 -> 5, got " .. tostring(HG.WALLET_SHARDS))
want(HG.WALLET_GLIMMER == 0, "Glimmer drops once: 20 -> 0, got " .. tostring(HG.WALLET_GLIMMER))
want(HG.SHARD_SPENDS == 1 and HG.GLIMMER_SPENDS == 1,
    "one Shard spend and one Glimmer spend, got " .. tostring(HG.SHARD_SPENDS) .. "/" .. tostring(HG.GLIMMER_SPENDS))
want(HG.BUY_CALLS == 1 and HG.BUY_ARGS[1] == "pick_up" and HG.BUY_ARGS[2] == "buy",
    "Shop.buy delegates pick_up once to Outfitters")
local nextRow = findItem(Shop.state(player))
want(nextRow.name == "Copper Pickaxe" and nextRow.price == 650 and nextRow.glimmer == 45,
    "next shop row is Copper 650/45")
want(nextRow.canBuy == false, "5 Shards cannot buy Copper")
local again = Shop.buy(player, "pick_up", "buy")
want(again.ok == false, "second buy without funds is refused")
want(HG.WALLET_SHARDS == 5 and HG.SHARD_SPENDS == 1, "refused buy does not take Shards again")
print(string.format("AUDIT_SHOP shards=%d glimmer=%d pick=%d spends=%d/%d next=%s %d/%d",
    HG.WALLET_SHARDS, HG.WALLET_GLIMMER, HG.PICK, HG.SHARD_SPENDS, HG.GLIMMER_SPENDS,
    nextRow.name, nextRow.price, nextRow.glimmer))
'''


def _shop_spec() -> str:
    shop = text(SERVER / "Shop.luau")
    shop = shop.replace(
        'local GradeLabel = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("GradeLabel"))',
        "local GradeLabel = GradeLabelMod")
    shop = shop.replace(
        'local PickaxeLadder = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("PickaxeLadder"))',
        "local PickaxeLadder = PickaxeLadderMod")
    shop = shop.replace(
        'local Outfitters = require(script.Parent.Parent:WaitForChild("Outfitters"))',
        "local Outfitters = HG.OUTFITTERS")
    shop = shop.replace(
        'local WalletMod = require(script.Parent:WaitForChild("Wallet"))',
        "local WalletMod = HG.WALLET")
    shop = shop.replace(
        'local Growth = require(script.Parent.Parent:WaitForChild("GemGrowth"))',
        "local Growth = HG.GROWTH")
    ladder = text(SHARED / "PickaxeLadder.luau")
    modules = '''
local PickaxeLadderMod = (function()
''' + ladder + '''
end)()
local GradeLabelMod = { number = function() return 1 end, of = function() return "I" end }
local Shop = (function()
''' + shop + '''
end)()
'''
    return BASE_SHIM + "\n" + SHOP_SETUP + "\n" + modules + "\n" + SHOP_ASSERT


class ShopBuyAuditTest(unittest.TestCase):
    def test_stone_row_and_single_spend(self) -> None:
        output = _run(_shop_spec())
        self.assertIn("AUDIT_SHOP shards=5 glimmer=0 pick=2 spends=1/1 next=Copper Pickaxe 650/45", output)


# ---------------------------------------------------------------------------
# Step 1-2 spawn + movement: engine physics/input cannot run headless, so check
# the production guard and wiring that own each failure mode.
# ---------------------------------------------------------------------------
class SpawnAndMoveAuditTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.guard = text(SERVER / "ServerGuard.luau")
        cls.girl_cards = text(SERVER / "GirlCards.luau")
        cls.blocky = text(SERVER / "BlockyBody.luau")
        cls.moves = text(CLIENT / "PlayerMoves.luau")
        cls.config = text(SHARED / "Config.luau")
        cls.stamina = text(SHARED / "SprintStamina.luau")
        cls.save = text(SERVER / "Save.luau")

    def test_step_1_spawn_guard_prevents_fall_and_death_loop(self) -> None:
        self.assertIn('require(script.Parent:WaitForChild("ServerGuard")).start()', self.girl_cards)
        self.assertIn('require(script.Parent:WaitForChild("BlockyBody")).start()', self.girl_cards)
        self.assertIn('{ "HG_Town_G0", "HG_Town_G9_Props" }', self.guard)
        self.assertIn('{ "HG_Wellmouth_G0", "HG_Wellmouth_G9_Props" }', self.guard)
        self.assertIn("local VILLAGE_SPAWN = Vector3.new(4000, 3.5, 812)", self.guard)
        self.assertIn("local DEAD_LINE = -60", self.guard)
        self.assertIn(
            "good.CFrame = CFrame.new(Vector3.new(good.Position.X, floorY - good.Size.Y * 0.5, good.Position.Z))",
            self.guard)
        self.assertIn('plate.Name = "HG_SpawnFloor"', self.guard)
        self.assertIn("plate.CanCollide = true", self.guard)
        self.assertIn("plate.Anchored = true", self.guard)
        self.assertIn("h.RequiresNeck = false", self.guard)
        self.assertIn("leg.CanCollide = true", self.guard)
        self.assertIn("player.RespawnLocation = good", self.guard)
        self.assertIn("moveToVillage(char)", self.guard)
        frozen = [line for line in self.blocky.splitlines()
                  if "WalkSpeed" in line and "0" in line and not line.strip().startswith("--")]
        self.assertEqual([], frozen)
        self.assertIn("HipHeight", self.blocky)
        self.assertRegex(self.save, r"pick\s*=\s*1")
        self.assertNotIn("BETA_Freeze", self.guard + self.blocky)

    def test_step_2_move_and_sprint_wiring(self) -> None:
        self.assertRegex(self.config, r"Config\.walkSpeed\s*=\s*18")
        self.assertRegex(self.config, r"Config\.sprintSpeed\s*=\s*26")
        self.assertIn("local WALK_SPEED = Config.walkSpeed or 18", self.moves)
        self.assertIn("local SPRINT_SPEED = Config.sprintSpeed or 26", self.moves)
        self.assertIn("Enum.KeyCode.LeftShift", self.moves)
        self.assertIn("Enum.KeyCode.RightShift", self.moves)
        self.assertIn("if input.KeyCode == Enum.KeyCode.LeftShift or input.KeyCode == Enum.KeyCode.RightShift then",
                      self.moves)
        self.assertIn("local function stepSprint(dt)", self.moves)
        self.assertIn("local sprintReady = wantsSprint and not stamina.exhausted and stamina.value > 0", self.moves)
        self.assertIn("speed = if sprintReady then SPRINT_SPEED else WALK_SPEED", self.moves)
        self.assertIn("hum.WalkSpeed = speed", self.moves)
        self.assertIn("HG_Sprint", self.moves)
        self.assertIn("sprintAllowed(hum)", self.moves)
        self.assertIn("MoveDirection", self.moves)
        self.assertIn("touchHeld >= HOLD", self.moves)
        self.assertIn("SprintStamina.step(stamina, wantsSprint, dt)", self.moves)
        self.assertIn("function SprintStamina.step", self.stamina)
        self.assertIn("function SprintStamina.spend", self.stamina)


if __name__ == "__main__":
    unittest.main()
