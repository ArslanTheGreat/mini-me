--!nonstrict
-- ServerScriptService/BetaServer/CreatureShells
-- Pass 69: every creature gets a head part with a pivot at the neck, driven by a HeadTurn Motor6D.
-- Crest, eyes and antennae move onto it, so a turn carries them.

local Shells = {}
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

-- PASS 229: A NAME MATCH MUST NEVER REACH A PLAYER. `start()` walks every descendant of Workspace for a model
-- called CaveBat, GlowMoth, RockBeetle or Mundane_Lion, and `Mundane_Lion` is also the test player's username, so
-- the player's own character was collected here and rebuilt as a creature shell - Body, neck motor, Head welded on -
-- which is why the player joined a model with a Humanoid, Body Colors and a health script and no limbs at all.
-- The engine's ownership check is the guard: a model that a player owns is not a creature, whatever it is called.
-- Pass 3 round 6: comparing player.Name with model.Name also skipped the real town lion model `Mundane_Lion`
-- whenever the owner/test account `Mundane_Lion` was in the server. Ownership is model identity only.
local function ownedByPlayer(model): boolean
	if Players:GetPlayerFromCharacter(model) then
		return true
	end
	local hum = model:FindFirstChildOfClass("Humanoid")
	if hum and hum.Player then
		return true
	end
	for _, player in ipairs(Players:GetPlayers()) do
		if player.Character == model then
			return true
		end
	end
	return false
end

local function firstPart(model, names)
	for _, n in ipairs(names) do
		local d = model:FindFirstChild(n, true)
		if d and d:IsA("BasePart") then
			return d
		end
	end
	return nil
end

-- Pass 5 round 11: the same kind lookup as CreatureLife. A Kind attribute or a prefixed W02/W03
-- name (HG_Creature_W03_02_crab) gets a NeckPivot and HeadTurn, not only the four exact BETA names.
local WANTED = { CaveBat = true, GlowMoth = true, LanternMoth = true, RockBeetle = true, CaveCrab = true, SandSkitter = true, GeodeGrub = true, Mundane_Lion = true }
-- Pass 8 round 6: the alias table is shared with CreatureLife and CreatureIdle.
local CreatureKinds = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("CreatureKinds"))
local KIND_ALIASES = CreatureKinds.ALIASES
local function slug(text): string
	return string.gsub(string.lower(tostring(text)), "[%s_%-]", "")
end
local function kindOf(model): string?
	local attr = model:GetAttribute("Kind")
	if type(attr) == "string" then
		local found = KIND_ALIASES[slug(attr)]
		if found then
			return found
		end
	end
	local name = slug(model.Name)
	if KIND_ALIASES[name] then
		return KIND_ALIASES[name]
	end
	local best, longest = nil, 0
	for alias, kind in pairs(KIND_ALIASES) do
		if #alias > longest and string.sub(name, -#alias) == alias then
			best, longest = kind, #alias
		end
	end
	return best
end

local heads = {}

-- Pass 6 round 4: not every creature names its head part `Head` or `Crest`; W02/W03 models use
-- skull, muzzle, snout, beak, jaw, face or horn pieces, and some insects only have eyes. Try the clear
-- head names first, then an eye as the neck anchor, so these creatures still get a NeckPivot and HeadTurn.
local HEAD_NAMES = { "Head", "Crest", "Skull", "Muzzle", "Snout", "Beak", "Face", "Jaw", "Mouth", "Horn", "Tusk", "Mandible", "Frill", "Eye" }
local HEAD_PIECES = {}
for _, n in ipairs(HEAD_NAMES) do
	HEAD_PIECES[n] = true
end
HEAD_PIECES.Antenna = true

local function isHeadName(name: string): boolean
	if HEAD_PIECES[name] then
		return true
	end
	-- Pass 7 round 9: prefixed head names such as Head_01 or Muzzle_Left use the same stem list.
	local stem = string.match(tostring(name), "^([%a]+)")
	return stem ~= nil and HEAD_PIECES[stem] == true
end

local function headPart(model)
	local exact = firstPart(model, HEAD_NAMES)
	if exact then
		return exact
	end
	for _, d in ipairs(model:GetDescendants()) do
		if d:IsA("BasePart") and isHeadName(d.Name) then
			return d
		end
	end
	return nil
end

local function build(model, size)
	if model:FindFirstChild("NeckPivot") then
		return nil
	end
	local body = firstPart(model, { "Body", "Shell", "Torso", "HumanoidRootPart" })
	local oldHead = headPart(model)
	if not body or not oldHead then
		return nil
	end
	local pivotCF = oldHead.CFrame
	local neck = Instance.new("Part")
	neck.Name = "NeckPivot"
	neck.Size = size
	neck.Transparency = 1
	neck.CanCollide = false
	neck.CanQuery = false
	neck.CanTouch = false
	neck.Massless = true
	neck.Anchored = false
	neck.CFrame = pivotCF
	neck.Parent = model
	local motor = Instance.new("Motor6D")
	motor.Name = "HeadTurn"
	motor.Part0 = body
	motor.Part1 = neck
	motor.C0 = body.CFrame:ToObjectSpace(pivotCF)
	motor.C1 = CFrame.new()
	motor.Parent = body
	local moved = 0
	for _, d in ipairs(model:GetDescendants()) do
		if d:IsA("BasePart") and d ~= neck and d ~= body then
			if isHeadName(d.Name) then
				local weld = Instance.new("WeldConstraint")
				weld.Part0 = neck
				weld.Part1 = d
				weld.Parent = d
				moved += 1
			end
		end
	end
	table.insert(heads, { model = model.Name, neck = neck })
	return moved
end

local started = false

function Shells.start()
	if started then
		return
	end
	started = true
	heads = {}
	local _wanted = WANTED
	local lines = {}
	for _, m in ipairs(workspace:GetDescendants()) do
		if m:IsA("Model") and kindOf(m) and not ownedByPlayer(m) then
			if not m:FindFirstChild("NeckPivot") then
				local ok, moved = pcall(build, m, Vector3.new(0.5, 0.5, 0.5))
				if not ok then
					table.insert(lines, string.format("%s (%s): build failed: %s", m.Name, m.Parent and m.Parent.Name or "?", tostring(moved)))
				elseif moved then
					table.insert(lines, string.format("%s (%s): neck pivot, %d parts moved onto it", m.Name, m.Parent and m.Parent.Name or "?", moved))
				else
					table.insert(lines, string.format("%s (%s): no body or head found; children %d, body %s, crest %s",
						m.Name, m.Parent and m.Parent.Name or "?", #m:GetChildren(),
						tostring(m:FindFirstChild("Body")), tostring(m:FindFirstChild("Crest"))))
				end
			end
		end
	end
	print(string.format("[Shells] %d creatures given a neck pivot", #heads))
	for _, l in ipairs(lines) do
		print("[Shells] " .. l)
	end
end

return Shells
