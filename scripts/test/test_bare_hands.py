"""Bare-hand mining gates.

Master's rule now: a bare hand does nothing without a pickaxe in hand.
The real `PhysicalMining.strike` is loaded headless with a small Roblox shim, the real
`Config` and `PickaxeLadder` are loaded, and the seams are plain fake models.

What this checks:
- a bare hand strike is refused before any effect, seam/counter/shards/impact stay untouched;
- a player with a pickaxe still only refuses a seam whose tier is above BETA_Pick, with exact text.
"""
from __future__ import annotations

import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta"
SERVER = BETA / "src" / "server"
CLIENT = BETA / "src" / "client"
SHARED = BETA / "src" / "shared"


def text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def _luau() -> str | None:
    for candidate in (ROOT / ".tools" / "luau", ROOT / ".tools" / "dl" / "luau" / "luau"):
        if candidate.exists():
            return str(candidate)
    return shutil.which("luau") or shutil.which("luau.exe")


SPEC = r'''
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
    if className == "BasePart" and (self.ClassName == "Part" or self.ClassName == "MeshPart" or self.ClassName == "WedgePart") then return true end
    if className == "Instance" then return true end
    return false
end
function InstanceMethods:Destroy()
    if self.Parent and self.Parent._children then
        for i, child in ipairs(self.Parent._children) do
            if child == self then table.remove(self.Parent._children, i); break end
        end
    end
    rawset(self, "Parent", nil)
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
    HG.IMPACT = (HG.IMPACT or 0) + 1
end
function InstanceMethods:FireAllClients(...) end
function InstanceMethods:FireServer(...) end
function InstanceMethods:WaitForChild(name, timeout)
    local found = self:FindFirstChild(name)
    if found then return found end
    error("no child " .. tostring(name))
end

local function newInstance(className)
    local self = {
        ClassName = className,
        Name = "",
        Parent = nil,
        _children = {},
        _attributes = {},
        _props = {},
        Position = Vector3.new(0, 0, 0),
        Size = Vector3.new(1, 1, 1),
        Transparency = 0,
        LocalTransparencyModifier = 0,
        CFrame = CFrame.new(0, 0, 0),
    }
    setmetatable(self, {
        __index = function(t, k)
            if k == "OnServerEvent" or k == "OnClientEvent" or k == "Triggered" or k == "Touched"
                or k == "Equipped" or k == "Unequipped" or k == "Activated" or k == "ChildAdded"
                or k == "ChildRemoved" or k == "Died" then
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
            if k == "Parent" then
                local old = rawget(t, "Parent")
                if old and old._children then
                    for i, child in ipairs(old._children) do
                        if child == t then table.remove(old._children, i); break end
                    end
                end
                rawset(t, "Parent", v)
                if v and v._children then table.insert(v._children, t) end
            elseif k == "Name" or k == "ClassName" then
                rawset(t, k, v)
            else
                local props = rawget(t, "_props")
                if not props then props = {}; rawset(t, "_props", props) end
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
    if k == "LookVector" then return Vector3.new(0, 0, -1) end
    return CFMethods[k]
end
CFMethods.__mul = function(a, b)
    if b and b.Position then
        return CFrame.new(a.Position + b.Position)
    end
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

HG = { CLOCK = 0, IMPACT = 0 }
TweenInfo = { new = function() return {} end }
TweenService = { Create = function() return { Play = function() end, Cancel = function() end } end }
task = {
    delay = function(_, fn) if fn then fn() end end,
    wait = function() end,
    spawn = function(fn) if fn then fn() end end,
}
HG.CLOCK = 0
os = { clock = function() return HG.CLOCK end }
typeof = function(v)
    if type(v) == "table" then
        if rawget(v, "ClassName") ~= nil then return "Instance" end
        local t = rawget(v, "__type")
        if t then return t end
    end
    return type(v)
end

local ReplicatedStorage = newInstance("ReplicatedStorage")
local Workspace = newInstance("Workspace")
function Workspace:GetServerTimeNow() return 1 end
HG.SERVICES = {
    ReplicatedStorage = ReplicatedStorage,
    TweenService = TweenService,
}
game = { GetService = function(_, name) return HG.SERVICES[name] end }
workspace = Workspace
script = {
    Parent = {
        WaitForChild = function(_, name) error("no sibling " .. tostring(name)) end,
        FindFirstChild = function() return nil end,
    },
}

local shards = 0
local function makePlayer(name, pick, withTool)
    local root = newInstance("Part")
    root.Name = "HumanoidRootPart"
    root.Position = Vector3.new(0, 0, 8)
    root.CFrame = CFrame.new(0, 0, 8)
    root.AssemblyLinearVelocity = Vector3.new(0, 0, 0)
    local character = newInstance("Model")
    character.Name = "Character"
    root.Parent = character
    if withTool then
        local tool = newInstance("Tool")
        tool.Name = "Starter Pickaxe"
        tool:SetAttribute("ToolId", "pickaxe")
        local handle = newInstance("Part")
        handle.Name = "Handle"
        handle.Parent = tool
        tool.Parent = character
    end
    local p = {
        ClassName = "Player",
        Name = name,
        UserId = 1,
        Character = character,
        _attributes = { BETA_Pick = pick or 1 },
    }
    function p:SetAttribute(k, v) self._attributes[k] = v end
    function p:GetAttribute(k) return self._attributes[k] end
    return p
end

local function makeSeam(name, need, pick)
    local seam = newInstance("Model")
    seam.Name = name
    seam:SetAttribute("Hits", need)
    seam:SetAttribute("Pick", pick or 1)
    seam:SetAttribute("Spent", false)
    seam:SetAttribute("Cavern", true)
    seam:SetAttribute("SeamTier", "timber")
    seam:SetAttribute("Grade", 1)
    seam:SetAttribute("GradeName", "I")
    local face = newInstance("Part")
    face.Name = "Cut face"
    face.Position = Vector3.new(0, 0, 0)
    face.Size = Vector3.new(4, 4, 4)
    face.Parent = seam
    return seam
end

local function makeFolder(...)
    local folder = newInstance("Folder")
    folder.Name = "Nodes"
    for _, child in ipairs({ ... }) do child.Parent = folder end
    return folder
end

HG.SIBLINGS = {
    Save = { toast = function(player, line) player:SetAttribute("BETA_Toast", line) end },
    MiningService = { _hit = function(player, seam) end },
    DeepWell = { addDust = function(player, amount)
        shards += amount
        player.shards = shards
        return shards
    end },
    VillageCavern = { DUST_BY_TIER = { timber = 5, village = 5, dark = 5, vault = 5, tutorial = 5 } },
    GirlGear = { dustOnHit = function() return 0 end, dropFromSeam = function() end },
}

Seams = nil
local Mining = require("./Harness")
local aim = Vector3.new(0, 0, -1)
local bad = 0
local function want(ok, what)
    if not ok then bad += 1; print("BAD " .. what) end
end

-- Bare hand with BETA_Pick 2 (unlocked but not in hand) on a 4-hit seam: refused, seam untouched.
local seam = makeSeam("Seam_bare", 4, 1)
HG.FOLDERS = { makeFolder(seam) }
local player = makePlayer("BareTester", 2)
for i = 1, 4 do
    HG.CLOCK = i * 2
    local ok = Mining.strike(player, aim)
    want(ok == false, "bare strike " .. i .. " refused")
end
local afterBare = seam:GetAttribute("MineStr")
want(afterBare == nil, "bare hand leaves seam untouched, got " .. tostring(afterBare))
want(shards == 0, "bare hand pays no Shards, got " .. tostring(shards))
want((HG.IMPACT or 0) == 0, "bare hand sends no pickaxe juice event, got " .. tostring(HG.IMPACT or 0))
want(player:GetAttribute("HG_LastRefusal") == "a bare hand cannot cut a seam; hold a pickaxe",
    "bare refusal names the pickaxe rule: " .. tostring(player:GetAttribute("HG_LastRefusal")))
print(string.format("BARE_BLOCK mineStr=%s shards=%d impact=%d", tostring(afterBare), shards, HG.IMPACT or 0))

-- Seam tier 2 with BETA_Pick 1 and a pickaxe in hand: the only refusal is the tier requirement.
local seam2 = makeSeam("Seam_need2", 4, 2)
HG.FOLDERS = { makeFolder(seam2) }
local player2 = makePlayer("TierTester", 1, true)
HG.CLOCK = 20
local r = Mining.strike(player2, aim)
want(r == false, "tier 2 seam refuses a tier 1 player")
want(player2:GetAttribute("HG_LastRefusal") == "This seam needs a Stone Pickaxe.",
    "refusal names the tier: " .. tostring(player2:GetAttribute("HG_LastRefusal")))
want(player2:GetAttribute("BETA_Toast") == "This seam needs a Stone Pickaxe.",
    "toast names the tier: " .. tostring(player2:GetAttribute("BETA_Toast")))
want(seam2:GetAttribute("MineStr") == nil, "refused tier leaves the seam untouched")
want((HG.IMPACT or 0) == 0, "refused tier sends no pickaxe juice")
print("REFUSAL=" .. tostring(player2:GetAttribute("HG_LastRefusal")))

-- Pass 336 Forge-style hit: enough power lands one hit, a second click in the gap is refused,
-- and a seam past the 13-stud reach is refused with the seam untouched.
local seam3 = makeSeam("Seam_hit2", 4, 2)
HG.FOLDERS = { makeFolder(seam3) }
local player3 = makePlayer("HitTester", 2, true)
HG.CLOCK = 40
local landed = Mining.strike(player3, aim)
want(landed == true, "a tier 2 pick lands one hit on a tier 2 seam")
want(seam3:GetAttribute("MineStr") == 1, "one hit lands, MineStr 1, got " .. tostring(seam3:GetAttribute("MineStr")))
HG.CLOCK = 40.1
local again = Mining.strike(player3, aim)
want(again == false, "a second click inside the swing gap is refused")
want(seam3:GetAttribute("MineStr") == 1, "one hit per click, MineStr still 1")
local seam4 = makeSeam("Seam_far", 4, 1)
for _, part in ipairs(seam4:GetDescendants()) do
    if part:IsA("BasePart") then part.Position = Vector3.new(0, 0, -20) end
end
HG.FOLDERS = { makeFolder(seam4) }
local player4 = makePlayer("FarTester", 1, true)
HG.CLOCK = 60
local far = Mining.strike(player4, aim)
want(far == false, "a seam past reach 13 is refused")
want(seam4:GetAttribute("MineStr") == nil, "out of range seam is untouched")
print("HIT_OK mineStr=" .. tostring(seam3:GetAttribute("MineStr")) .. " cooldown=" .. tostring(again == false) .. " far=" .. tostring(far == false))
print("BAD=" .. tostring(bad))
if bad > 0 then error("bare hands spec failed") end
'''


def _run_spec() -> str:
    return _run_luau_spec(SPEC)


def _run_luau_spec(spec_text: str) -> str:
    binary = _luau()
    if not binary:
        raise unittest.SkipTest("no luau binary: run bash scripts/setup_tools.sh luau")
    shop = text(SERVER / "PhysicalMining.luau")
    harness = shop
    harness = harness.replace(
        'require(game:GetService("ReplicatedStorage"):WaitForChild("Shared"):WaitForChild("Config"))',
        'require("./Config")')
    harness = harness.replace(
        'require(game:GetService("ReplicatedStorage"):WaitForChild("Shared"):WaitForChild("GradeLabel"))',
        'require("./GradeLabel")')
    harness = harness.replace(
        'require(game:GetService("ReplicatedStorage"):WaitForChild("Shared"):WaitForChild("Seams"))',
        'require("./Seams")')
    harness = harness.replace(
        'require(game:GetService("ReplicatedStorage"):WaitForChild("Shared"):WaitForChild("PickaxeLadder"))',
        "PickaxeLadderMod")
    harness = harness.replace(
        'require(game:GetService("ReplicatedStorage"):WaitForChild("Shared"):WaitForChild("PickaxeHit"))',
        "PickaxeHitMod")
    start = harness.index("local function sibling(name: string)")
    end = harness.index("PhysicalMining.sibling = sibling")
    harness = harness[:start] + "local function sibling(name: string)\n\treturn HG.SIBLINGS[name]\nend\n\n" + harness[end:]
    ladder = text(SHARED / "PickaxeLadder.luau")
    config = text(SHARED / "Config.luau").replace(
        "local PickaxeLadder = require(script.Parent.PickaxeLadder)",
        "local PickaxeLadder = PickaxeLadderMod")
    harness = harness.replace("require(\"./Config\")", "ConfigMod")
    harness = harness.replace("require(\"./GradeLabel\")", "GradeLabelMod")
    harness = harness.replace("require(\"./Seams\")", "SeamsMod")
    clip = text(SHARED / "PickaxeClip.luau")
    hit = text(SHARED / "PickaxeHit.luau").replace(
        'local PickaxeClip = require(script.Parent:WaitForChild("PickaxeClip"))',
        "local PickaxeClip = PickaxeClipMod")
    seams = '''local SeamsMod = (function()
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
'''
    modules = (
        "local PickaxeLadderMod = (function()\n" + ladder + "\nend)()\n"
        "local ConfigMod = (function()\n" + config + "\nend)()\n"
        "local GradeLabelMod = { number = function() return 1 end, of = function() return \"I\" end }\n"
        + seams +
        "local PickaxeClipMod = (function()\n" + clip + "\nend)()\n"
        "local PickaxeHitMod = (function()\n" + hit + "\nend)()\n"
        "local Harness = (function()\n" + harness + "\nend)()\n"
    )
    spec = spec_text.replace('local Mining = require("./Harness")', modules + "local Mining = Harness")
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        (folder / "spec.luau").write_text(spec, encoding="utf-8")
        run = subprocess.run([binary, str(folder / "spec.luau")], cwd=folder,
                             capture_output=True, text=True, timeout=120)
    if run.returncode != 0:
        raise AssertionError(run.stdout + run.stderr)
    return run.stdout


class BareHandSourceTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.mining = text(SERVER / "PhysicalMining.luau")
        cls.mine = text(SERVER / "MineLife.luau")
        cls.client = text(CLIENT / "MineLifeClient.luau")
        cls.swing = text(SHARED / "PickaxeSwing.luau")

    def test_no_old_no_pickaxe_refusal_remains(self) -> None:
        for name, source in (("PhysicalMining", self.mining), ("MineLife", self.mine),
                             ("MineLifeClient", self.client), ("PickaxeSwing", self.swing)):
            self.assertNotIn("no pickaxe in the hand", source, name)

    def test_bare_hand_swing_reaches_the_server(self) -> None:
        self.assertIn("if not toolOnCharacter() then", self.client,
                      "the client must gate the R6 arm swing on a pickaxe in hand")
        self.assertIn("bare hand does nothing", self.client)
        self.assertIn("swingArm(function()", self.client)
        self.assertIn('PickaxeSwing.play(ch, "swing", onImpact)', self.client)
        self.assertIn("ev:FireServer(aim)", self.client)
        self.assertIn("if hasPickaxe and pick >= 2 and hits % 3 == 0 then", self.mining)
        self.assertIn("if fx and hasPickaxe then", self.mining)

    def test_refusal_names_bare_hand_and_tier(self) -> None:
        self.assertIn("if not PickaxeHit.powerMeets(tierPick, need) then", self.mining)
        self.assertIn('local line = string.format("This seam needs a %s.", Config.picks[need] or "better pick")', self.mining)
        self.assertIn("pcall(Save.toast, player, line)", self.mining)
        self.assertIn("if not hasPickaxe then", self.mining)
        self.assertIn('return refuse(player, "a bare hand cannot cut a seam; hold a pickaxe")', self.mining)
        self.assertNotIn("if not pick then", self.mine)
        self.assertNotIn("if not tool or not handle then", self.swing)


class BareHandHeadlessTest(unittest.TestCase):
    def test_bare_hands_are_refused_and_pick_refusal_is_only_tier(self) -> None:
        output = _run_spec()
        self.assertIn("BARE_BLOCK mineStr=nil shards=0 impact=0", output)
        self.assertIn("REFUSAL=This seam needs a Stone Pickaxe.", output)
        self.assertIn("BAD=0", output)

    def test_stat_hit_lands_with_power_one_hit_per_click_and_range(self) -> None:
        output = _run_spec()
        self.assertIn("HIT_OK mineStr=1 cooldown=true far=true", output)
        self.assertIn("BAD=0", output)


if __name__ == "__main__":
    unittest.main()
