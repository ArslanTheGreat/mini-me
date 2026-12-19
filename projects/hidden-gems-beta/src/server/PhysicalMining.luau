--!nonstrict
-- ServerScriptService/BetaServer/PhysicalMining
-- The pickaxe is physical. A swing aims where the player looks, the seam takes a real hit, the
-- face cracks in four stages, chips fly, and the last hit collapses it into chunks with a core.
-- Every swing still calls MiningService._hit, so the Shards, the core count and the card stay
-- exactly where they were.

local Players = game:GetService("Players")
local TweenService = game:GetService("TweenService")
local CollectionService = game:GetService("CollectionService")

local PhysicalMining = {}

local STAGES = { "INTACT", "CRACKED", "CHIPPED", "BROKEN" }
local RANK = {
	C = Color3.fromRGB(206, 212, 214),
	B = Color3.fromRGB(138, 206, 120),
	A = Color3.fromRGB(78, 224, 230),
	S = Color3.fromRGB(176, 132, 242),
}
local TIER_RANK = { timber = "C", dark = "B", vault = "S", village = "C" }

local Config = require(game:GetService("ReplicatedStorage"):WaitForChild("Shared"):WaitForChild("Config"))
-- Pass 146: a map ore node wears one roman letter; this turns it back into the 1 to 5 the core table counts in.
local GradeLabel = require(game:GetService("ReplicatedStorage"):WaitForChild("Shared"):WaitForChild("GradeLabel"))
local PickaxeLadder = require(game:GetService("ReplicatedStorage"):WaitForChild("Shared"):WaitForChild("PickaxeLadder"))
-- Pass 336: the Forge-style stat-driven hit rule: in range and pick power meets the seam requirement.
local PickaxeHit = require(game:GetService("ReplicatedStorage"):WaitForChild("Shared"):WaitForChild("PickaxeHit"))
local GAP = Config.economy.toolSwingGap
local REACH = PickaxeHit.REACH -- 13 studs, same as the tool Reach attribute and the client fallback

-- Pass 161: the mining remotes are made HERE, not only in MineLife. A place where MineLife is absent left
-- `MineLifeRemotes` missing, so `MineLifeClient` waited its 30 s and then swung with no remote at all: the arm
-- moved, the blow never left the client, and nothing said why. This module now owns the folder and the Swing
-- listener for the seam, and MineLife keeps its creatures.
local remotesFolder: Folder? = nil
local swingBound: RemoteEvent? = nil

local REMOTE_NAMES = { "Swing", "Impact", "Pickup", "CorePop" }

-- Pass 4 round 14: an existing folder can be missing a remote; fill only the missing ones.
local function ensureRemotes(folder: Folder)
	-- Pass 46 round 13: a non-Instance folder must not be walked for remotes.
	if typeof(folder) ~= "Instance" then
		return
	end
	for _, name in ipairs(REMOTE_NAMES) do
		if not folder:FindFirstChild(name) then
			local ev = Instance.new("RemoteEvent")
			ev.Name = name
			ev.Parent = folder
		else
			-- Pass 5 round 15: replace a same-named child that is not a RemoteEvent.
			local existing = folder:FindFirstChild(name)
			if not existing:IsA("RemoteEvent") then
				existing:Destroy()
				local ev = Instance.new("RemoteEvent")
				ev.Name = name
				ev.Parent = folder
			end
		end
	end
end

local function miningRemotes(): Folder?
	local folder = game:GetService("ReplicatedStorage"):FindFirstChild("MineLifeRemotes")
	-- Pass 20 round 7: a same-named child that is not a Folder must not be used as the remotes folder.
	if folder and not folder:IsA("Folder") then
		folder:Destroy()
		folder = nil
	end
	if folder then
		ensureRemotes(folder)
		remotesFolder = folder
		return folder
	end
	if not remotesFolder or not remotesFolder.Parent then
		local made = Instance.new("Folder")
		made.Name = "MineLifeRemotes"
		made.Parent = game:GetService("ReplicatedStorage")
		ensureRemotes(made)
		remotesFolder = made
		print("[Mining] MineLifeRemotes made here: Swing, Impact, Pickup, CorePop")
	end
	return remotesFolder
end

-- One listener for the seam, bound to whatever Swing remote is current. MineLife can destroy and rebuild the
-- folder at any time, so the binding follows the instance rather than the name.
local function bindSwing()
	local folder = miningRemotes()
	local swing = folder and folder:FindFirstChild("Swing")
	if not swing or not swing:IsA("RemoteEvent") or swing == swingBound then
		return
	end
	swingBound = swing
	swing.OnServerEvent:Connect(function(player, dir, request, expected, repeating)
		local aim = if typeof(dir) == "Vector3" then dir else nil
		-- A repeat may only narrow the normal server pick. Never accept a
		-- replacement if the original instance disappeared in transit.
		if repeating and (typeof(expected) ~= "Instance" or not expected:IsA("Model")) then return end
		local ok, target, readyAt = PhysicalMining.strike(player, aim, if repeating then expected else nil)
		if type(request) == "number" and request > 0 and request < math.huge and player.Parent then
			local keep = ok and target and target.Parent and not target:GetAttribute("Spent")
			swing:FireClient(player, request, if keep then target else nil, readyAt)
		end
	end)
	print("[Mining] the Swing remote runs PhysicalMining.strike")
end

-- Pass 133: the air of the mine lives in MineAir (dust, settle, hum on one loop). It is optional, so a
-- place without it still plays with the old single sound.
local MineAir = nil
local function mineAir()
	if MineAir == nil then
		local ok, mod = pcall(function()
			return require(script.Parent:WaitForChild("MineAir", 5))
		end)
		MineAir = if ok then mod else false
	end
	return MineAir or nil
end

-- tool feel: a better pick swings sooner and lands a power blow every third hit
-- Pass 3 round 18: hit flash colour comes from PickaxeLadder glow, not a stale duplicate table.
local function ladderTrailColour(index: number): Color3
	local row = PickaxeLadder.rows[index]
	local glow = row and row.glow
	-- Pass 32 round 19: non-number, non-string glow channels must not be passed to tonumber.
	if type(glow) ~= "table" then
		glow = nil
	else
		local function glowChannel(value)
			if type(value) ~= "number" and type(value) ~= "string" then
				return nil
			end
			return value
		end
		glow = { glowChannel(glow[1]), glowChannel(glow[2]), glowChannel(glow[3]) }
	end
	-- Pass 27 round 13: non-finite ladder glow channels must use the white fallback.
	local r, g, b = tonumber(glow and glow[1]), tonumber(glow and glow[2]), tonumber(glow and glow[3])
	if type(glow) == "table" and r and g and b and r == r and g == g and b == b and math.abs(r) ~= math.huge and math.abs(g) ~= math.huge and math.abs(b) ~= math.huge then
		glow = { math.clamp(math.floor(r), 0, 255), math.clamp(math.floor(g), 0, 255), math.clamp(math.floor(b), 0, 255) }
		return Color3.fromRGB(glow[1], glow[2], glow[3])
	end
	return Color3.fromRGB(255, 255, 255)
end
local TOOL = {}
for i = 1, #GAP do
	TOOL[i] = { gap = GAP[i], power = if i == 1 then 0 else 1, trail = ladderTrailColour(i) }
end

-- Pass 149: a map place may not have these siblings at all. A `WaitForChild` with no timeout waited for
-- ever on the first breaking swing, and the place answered HTTP 524. Every wait now has a timeout, and a
-- missing sibling returns nil, so the caller gives a plain line and plays on. When the sibling is there the
-- call is the same call as before.
local SIBLING_TIMEOUT = 2
local siblings = {}

local function sibling(name: string)
	-- Pass 46 round 09: a non-string name must not reach FindFirstChild or WaitForChild.
	if type(name) ~= "string" then
		return nil
	end
	local known = siblings[name]
	if known ~= nil then
		return known or nil
	end
	local leaf = script.Parent:FindFirstChild(name)
	if not leaf then
		local ok, later = pcall(function()
			return script.Parent:WaitForChild(name, SIBLING_TIMEOUT)
		end)
		leaf = if ok then later else nil
	end
	if not leaf or not leaf:IsA("ModuleScript") then
		siblings[name] = false
		return nil
	end
	local ok, module = pcall(require, leaf)
	if not ok then
		siblings[name] = false
		return nil
	end
	siblings[name] = module
	return module
end

PhysicalMining.sibling = sibling

local lastSwing = {}
-- Pass 7 round 7: last body per player, so a respawn clears the old swing clock.
local lastChar = {}
local brokeThis = {}
local hitsByTier = {}

local function part(parent, name, size, cf, color, material, extra)
	-- Pass 46 round 14: a non-Instance parent must not be assigned to the part.
	if parent ~= nil and typeof(parent) ~= "Instance" then
		return nil
	end
	local p = Instance.new("Part")
	p.Name = name
	p.Size = size
	p.CFrame = cf
	p.Color = color
	p.Material = material or Enum.Material.SmoothPlastic
	p.Anchored = true
	p.CanCollide = false
	p.CanQuery = false
	p.CanTouch = false
	p.TopSurface = Enum.SurfaceType.Smooth
	p.BottomSurface = Enum.SurfaceType.Smooth
	if extra then
		for k, v in pairs(extra) do
			p[k] = v
		end
	end
	p.Parent = parent
	return p
end

-- The pickaxe in the hand, or nil. A bare hand cannot cut a seam; the pick carries the tier gate and juice.
local function pickaxeInHand(player: Player): Tool?
	-- Pass 28 round 17: a non-Instance player must not be read for its character.
	if typeof(player) ~= "Instance" then
		return nil
	end
	local char = player.Character
	-- Pass 39 round 7: a non-Instance character must not be walked for tools.
	if char and typeof(char) ~= "Instance" then
		char = nil
	end
	if not char then
		return nil
	end
	for _, child in ipairs(char:GetChildren()) do
		if child:IsA("Tool") and child:GetAttribute("ToolId") == "pickaxe" and child.Enabled ~= false then
			local handle = child:FindFirstChild("Handle")
			if handle and handle:IsA("BasePart") then
				-- Pass 23 round 15: a hidden pickaxe is not a pickaxe in hand.
				local visT, visM = handle.Transparency, handle.LocalTransparencyModifier
				if type(visT) == "number" and visT == visT and math.abs(visT) ~= math.huge and visT < 1
					and type(visM) == "number" and visM == visM and math.abs(visM) ~= math.huge and visM < 1 then
					return child
				end
			end
		end
	end
	return nil
end

local function ladderModule()
	local ok, mod = pcall(function()
		return require(game:GetService("ReplicatedStorage"):WaitForChild("Shared"):WaitForChild("PickaxeLadder"))
	end)
	return if ok then mod else nil
end

local function toolOf(player: Player)
	-- Pass 46 round 12: a non-Instance player must not be read for attributes.
	if typeof(player) ~= "Instance" then
		return TOOL[1], 1
	end
	local pick = nil
	local tool = pickaxeInHand(player)
	if tool then
		local key = tool:GetAttribute("Tier")
		local L = ladderModule()
		if type(key) == "string" and L and L.byKey then
			local _, keyPick = L.byKey(key)
			if type(keyPick) == "number" then
				pick = keyPick
			end
		end
	end
	if type(pick) ~= "number" then
		pick = player:GetAttribute("BETA_Pick")
	end
	if type(pick) ~= "number" then
		pick = 1
	end
	-- Pass 21 round 17: a non-finite pick level must read as the first pick.
	if pick ~= pick or math.abs(pick) == math.huge then
		pick = 1
	end
	local index = math.clamp(math.floor(pick), 1, #TOOL)
	return TOOL[index] or TOOL[1], index
end

-- Pass 3 round 19: spatial sounds need a BasePart host; a seam Model gives 2D audio or none.
local function voiceHost(seam: Instance?): Instance?
	-- Pass 46 round 10: a non-Instance seam must not call :IsA.
	if seam ~= nil and typeof(seam) ~= "Instance" then
		return nil
	end
	if seam and seam:IsA("Model") then
		local primary = seam.PrimaryPart
		if primary and primary:IsA("BasePart") then
			return primary
		end
		local part = seam:FindFirstChildWhichIsA("BasePart", true)
		if part then
			return part
		end
	end
	return seam
end

-- one click sample, pitched by material, because uploads are not allowed
local function sound(parent: Instance, world: Vector3, kind: string)
	-- Pass 46 round 11: a non-Instance parent must not be used as a Sound parent.
	if parent ~= nil and typeof(parent) ~= "Instance" then
		return
	end
	local s = Instance.new("Sound")
	s.SoundId = "rbxassetid://6895079853"
	s.Volume = 0.22
	if kind == "timber" then
		s.PlaybackSpeed = 0.75
	elseif kind == "vault" then
		s.PlaybackSpeed = 1.85
	else
		s.PlaybackSpeed = 1.15
	end
	s.RollOffMaxDistance = 60
	s.Parent = voiceHost(parent) or parent
	s:Play()
	task.delay(1.2, function()
		-- Pass 7 round 9: the host can be destroyed before the sound cleanup fires.
		if s.Parent then
			s:Destroy()
		end
	end)
	_ = world
end

-- PASS 307: THE HIT PARTS ARE ONE POOL. A hit used to make 4 to 5 chip parts and 4 dust motes and then
-- destroy them, so every swing churned 9 parts on the server and copied them to every phone in the mine.
-- The pool is made once at boot, kept out of sight under the map, and a hit only moves and colours a slot.
-- Size: the fastest pick swings every 0.70 s (PickaxeLadder.GAP_MIN). A chip lives 1.5 s, so three hits
-- (15 chips) can be in the air at once. Dust lives 0.5 s, less than the gap, so 4 motes are enough.
-- If more hits land than the pool holds, the oldest slot is reused: the pool never grows and never shrinks.
local CHIP_SLOTS = 15
local DUST_SLOTS = 4
local PARK = CFrame.new(0, -500, 0)
local chipSlots = {}
local dustSlots = {}
local nextChip, nextDust = 0, 0
local hitPool = nil

local function parkChip(piece: BasePart)
	piece.Anchored = true
	piece.CanCollide = false
	piece.Transparency = 1
	piece.CastShadow = false
	piece.CFrame = PARK
	piece.AssemblyLinearVelocity = Vector3.zero
	piece.AssemblyAngularVelocity = Vector3.zero
end

-- Pass 6 round 15: a pool with a destroyed slot part must be rebuilt, not reused.
local function poolIntact(): boolean
	if #chipSlots ~= CHIP_SLOTS or #dustSlots ~= DUST_SLOTS then
		return false
	end
	for _, slot in ipairs(chipSlots) do
		if not slot.part or not slot.part.Parent then
			return false
		end
	end
	for _, slot in ipairs(dustSlots) do
		if not slot.part or not slot.part.Parent then
			return false
		end
	end
	return true
end

local function ensurePool()
	if hitPool and hitPool.Parent and poolIntact() then
		return hitPool
	end
	local holder = workspace:FindFirstChild("VillageCavern") or workspace
	local stale = holder:FindFirstChild("HG_HitPool")
	if stale then
		stale:Destroy()
	end
	local folder = Instance.new("Model")
	folder.Name = "HG_HitPool"
	-- PASS 307: persistent, so the 19 pool parts reach every phone once and never stream in on a hit
	folder.ModelStreamingMode = Enum.ModelStreamingMode.Persistent
	folder.Parent = holder
	hitPool = folder
	chipSlots = {}
	for _ = 1, CHIP_SLOTS do
		local piece = Instance.new("Part")
		piece.Name = "Chip"
		piece.Anchored = true
		piece.CanCollide = false
		piece.CanQuery = false
		piece.TopSurface = Enum.SurfaceType.Smooth
		piece.BottomSurface = Enum.SurfaceType.Smooth
		piece.Transparency = 1
		piece.CastShadow = false
		piece.CFrame = PARK
		piece.Parent = folder
		table.insert(chipSlots, { part = piece, token = 0, tween = nil })
	end
	dustSlots = {}
	for _ = 1, DUST_SLOTS do
		local mote = Instance.new("Part")
		mote.Name = "Dust"
		mote.Shape = Enum.PartType.Ball
		mote.Material = Enum.Material.SmoothPlastic
		mote.Anchored = true
		mote.CanCollide = false
		mote.CanQuery = false
		mote.CanTouch = false
		mote.CastShadow = false
		mote.Transparency = 1
		mote.CFrame = PARK
		mote.Parent = folder
		table.insert(dustSlots, { part = mote, token = 0, tween = nil })
	end
	print(string.format("[Mining] hit pool made once: %d chip slots, %d dust slots in %s", CHIP_SLOTS, DUST_SLOTS, folder:GetFullName()))
	return folder
end

local function debris(seam: Model, tier: string, rank: Color3, count: number, at: Vector3)
	ensurePool()
	-- the chips are the broken face, so they take the tier's break tint
	local tint = seam:GetAttribute("BreakTint")
	local colour = if typeof(tint) == "Color3" then tint else if tier == "timber" then Color3.fromRGB(228, 178, 106) else rank
	local material = if tier == "timber" then Enum.Material.WoodPlanks else Enum.Material.SmoothPlastic
	for _ = 1, count do
		nextChip = nextChip % #chipSlots + 1
		local slot = chipSlots[nextChip]
		local piece = slot.part
		slot.token += 1
		local token = slot.token
		if slot.tween then
			slot.tween:Cancel()
			slot.tween = nil
		end
		piece.Anchored = true
		piece.CanCollide = false
		piece.Transparency = 0
		piece.Size = Vector3.new(math.random(2, 5) / 10, math.random(2, 5) / 10, math.random(2, 5) / 10)
		piece.Color = colour
		piece.Material = material
		piece.CFrame = CFrame.new(at + Vector3.new(math.random(-8, 8) / 10, math.random(-6, 6) / 10, math.random(-8, 8) / 10))
		piece.Anchored = false
		piece.CanCollide = true
		piece.AssemblyLinearVelocity = Vector3.new(math.random(-14, 14), math.random(10, 22), math.random(-14, 14))
		piece.AssemblyAngularVelocity = Vector3.new(math.random(-12, 12), math.random(-12, 12), math.random(-12, 12))
		task.delay(0.9, function()
			-- Pass 9 round 20: a destroyed pooled chip must not be written by the late fade.
			if slot.token == token and piece and piece.Parent then
				slot.tween = TweenService:Create(piece, TweenInfo.new(0.5), { Transparency = 1 })
				slot.tween:Play()
			end
		end)
		task.delay(1.5, function()
			if slot.token == token and piece and piece.Parent then
				if slot.tween then
					slot.tween:Cancel()
					slot.tween = nil
				end
				parkChip(piece)
			end
		end)
	end
	_ = seam
end

-- Pass 153: the strike a player sees. Four dust motes at the blade point, alive for half a second and gone.
-- Parts only: no decal, no texture, no asset to load. Pass 307: the four motes are four pooled slots.
local function dust(at: Vector3, colour: Color3)
	ensurePool()
	for i = 1, 4 do
		nextDust = nextDust % #dustSlots + 1
		local slot = dustSlots[nextDust]
		local mote = slot.part
		slot.token += 1
		local token = slot.token
		if slot.tween then
			slot.tween:Cancel()
			slot.tween = nil
		end
		mote.Size = Vector3.new(0.42, 0.42, 0.42) * (0.7 + i * 0.12)
		mote.Color = colour
		mote.Transparency = 0.2
		mote.CFrame = CFrame.new(at + Vector3.new(math.random(-10, 10) / 20, math.random(-8, 8) / 20, math.random(-10, 10) / 20))
		slot.tween = TweenService:Create(mote, TweenInfo.new(0.42, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), {
			Size = mote.Size * 1.9,
			Transparency = 1,
			CFrame = mote.CFrame * CFrame.new(math.random(-8, 8) / 10, math.random(0, 10) / 10, math.random(-8, 8) / 10),
		})
		slot.tween:Play()
		task.delay(0.5, function()
			-- Pass 9 round 20: a destroyed pooled mote must not be written by the late hide.
			if slot.token == token and mote and mote.Parent then
				if slot.tween then
					slot.tween:Cancel()
					slot.tween = nil
				end
				mote.Transparency = 1
				mote.CFrame = PARK
				mote.Size = Vector3.new(0.42, 0.42, 0.42)
			end
		end)
	end
end

-- Pass 153: three readable stages on the face, drawn in parts and colour, never a decal.
--   1 CRACKED  one hairline,  2 CHIPPED  a wider crack with two branches,  3 BROKEN  the dark break face.
local function cracks(seam: Model, stage: number, at: Vector3, aim: Vector3)
	-- Pass 8 round 15: normalize the stage so a fractional or NaN value never draws the wrong crack face.
	-- Pass 31 round 20: a non-number, non-string stage must not be passed to tonumber.
	if type(stage) ~= "number" and type(stage) ~= "string" then
		stage = 0
	end
	local n = tonumber(stage)
	if not n or n ~= n then
		n = 0
	end
	stage = math.clamp(math.floor(n), 0, 3)
	local old = seam:FindFirstChild("Cracks")
	if old then
		old:Destroy()
	end
	if stage <= 0 then
		return
	end
	local folder = Instance.new("Folder")
	folder.Name = "Cracks"
	folder.Parent = seam
	local ink = Color3.fromRGB(30, 27, 30)
	local face = CFrame.lookAt(at, at + aim)
	if stage == 1 then
		part(folder, "Hairline", Vector3.new(1.7, 0.07, 0.07), face * CFrame.Angles(0, 0, math.rad(22)), ink,
			Enum.Material.SmoothPlastic, { Transparency = 0.05 })
	elseif stage == 2 then
		part(folder, "Crack", Vector3.new(2.2, 0.18, 0.18), face * CFrame.Angles(0, 0, math.rad(22)), ink,
			Enum.Material.SmoothPlastic, { Transparency = 0 })
		part(folder, "Branch", Vector3.new(1.2, 0.12, 0.12), face * CFrame.Angles(0, 0, math.rad(-34)) * CFrame.new(0.25, -0.35, 0), ink,
			Enum.Material.SmoothPlastic, { Transparency = 0 })
		part(folder, "Branch", Vector3.new(0.9, 0.12, 0.12), face * CFrame.Angles(0, 0, math.rad(64)) * CFrame.new(-0.2, 0.45, 0), ink,
			Enum.Material.SmoothPlastic, { Transparency = 0 })
	else
		-- the break face: a dark plate the width of the seam, readable from four studs away
		part(folder, "BreakFace", Vector3.new(2.7, 2.7, 0.12), face * CFrame.new(0, 0, 0.04), Color3.fromRGB(22, 18, 16),
			Enum.Material.SmoothPlastic, { Transparency = 0 })
		part(folder, "Crack", Vector3.new(2.4, 0.22, 0.22), face * CFrame.new(0, 0, 0.12) * CFrame.Angles(0, 0, math.rad(18)), ink,
			Enum.Material.SmoothPlastic, { Transparency = 0 })
	end
end

-- Pass 153: the break gets its own sound: the same tick, slower and a little louder, so a hit and a break
-- never sound the same. Nothing new is uploaded.
local function breakSound(seam: Model, tier: string)
	local s = Instance.new("Sound")
	s.SoundId = "rbxassetid://6895079853"
	s.Volume = 0.3
	s.PlaybackSpeed = if tier == "timber" then 0.55 else 0.82
	s.RollOffMaxDistance = 80
	s.Parent = voiceHost(seam) or seam
	s:Play()
	task.delay(1.4, function()
		if s.Parent then
			s:Destroy()
		end
	end)
end

-- the seam reacts: it loses a shard per stage and shakes
local function loseShard(seam: Model)
	for i = 6, 1, -1 do
		local shard = seam:FindFirstChild("Shard" .. i)
		if shard and shard:IsA("BasePart") and shard.Transparency < 0.7 then
			shard.Transparency = math.min(1, shard.Transparency + 0.45)
			shard.CanCollide = false
			return shard
		end
	end
	return nil
end

local function collapse(seam: Model, tier: string, rank: Color3)
	local pivot = seam:GetPivot()
	local breakTint = seam:GetAttribute("BreakTint")
	local chunkColour = if typeof(breakTint) == "Color3" then breakTint else rank
	for i = 1, 7 do
		local chunk = Instance.new("Part")
		chunk.Name = "Chunk"
		chunk.Size = Vector3.new(math.random(8, 18) / 10, math.random(8, 18) / 10, math.random(8, 18) / 10)
		chunk.Color = chunkColour
		chunk.Material = if tier == "timber" then Enum.Material.WoodPlanks else Enum.Material.SmoothPlastic
		chunk.CFrame = pivot * CFrame.new(math.random(-10, 10) / 10, math.random(-4, 8) / 10, math.random(-10, 10) / 10)
		chunk.Anchored = false
		chunk.CanCollide = true
		chunk.CanQuery = false
		chunk.Parent = workspace:FindFirstChild("VillageCavern") or workspace
		chunk.AssemblyLinearVelocity = Vector3.new(math.random(-10, 10), math.random(6, 16), math.random(-10, 10))
		task.delay(3, function()
			if chunk.Parent then
				TweenService:Create(chunk, TweenInfo.new(1), { Transparency = 1 }):Play()
			end
		end)
		task.delay(4, function()
			if chunk.Parent then
				chunk:Destroy()
			end
		end)
	end
end

-- the gem core: it pops out, glows in the rank colour, and it carries a cut prompt and a take prompt
-- Pass 128: a revealed core is a choice. E cuts it for Shards now, Q takes the whole core for the bench.
local TIER_KIND = { timber = "tier1", village = "tier1", dark = "seam", vault = "tier2" }

-- The Shards a loose core pays, read from the same Config table the Cutting House reads.
local function payLooseCore(player: Player, row): (boolean, string)
	local shards, glimmer = nil, 0
	local now = os.clock()
	local gradeBonus = 0
	local rawDawnUntil = player:GetAttribute("HG_DawnUntil")
	-- Pass 32 round 18: a non-number, non-string HG_DawnUntil must not be passed to tonumber.
	if type(rawDawnUntil) ~= "number" and type(rawDawnUntil) ~= "string" then
		rawDawnUntil = nil
	end
	if (tonumber(rawDawnUntil) or 0) > now
		and player:GetAttribute("HG_DawnCutReady") == true then
		gradeBonus = 1
	end
	local CuttingHouse = sibling("CuttingHouse")
	if not CuttingHouse then
		return false, "no Cutting House here, so no rate for this core"
	end
	pcall(function()
		shards, glimmer = CuttingHouse.rateFor(row, gradeBonus)
	end)
	if not shards then
		return false, "no Config rate for this core"
	end
	local Wallet = sibling("Wallet")
	if not Wallet then
		return false, "no Wallet here, so the cut pays nothing"
	end
	local paid, balance = Wallet.add(player, "shards", shards, "cut " .. tostring(row.label))
	if not paid then
		return false, "the wallet refused the cut"
	end
	if glimmer > 0 then
		Wallet.add(player, "glimmer", glimmer, "cut seam " .. tostring(row.label))
	end
	local paidGrade = if type(CuttingHouse.gradeNameFor) == "function" then CuttingHouse.gradeNameFor(row, gradeBonus) else tostring(row.gradeName)
	if gradeBonus > 0 then
		player:SetAttribute("HG_DawnCutReady", false)
		player:SetAttribute("HG_DawnCutUsed", now)
		print(string.format("[Mining] %s Dawn Hold: next cut pays one grade higher (%s)", player.Name, paidGrade))
	end
	local line = string.format("Cut %s: +%d Shards, %d in the wallet", tostring(paidGrade), shards, balance)
	return true, line
end

-- One revealed core at a spot. Both prompts ride on the part: E cuts, Q takes.
local function spawnCore(at: CFrame, player: Player, tier: string, forcedGrade: number?)
	local rank = RANK[TIER_RANK[tier] or "C"]
	local kind = TIER_KIND[tier] or "tier1"
	local tutorial = tier == "tutorial"
	local row = nil
	pcall(function()
		local SharedMining = require(game:GetService("ReplicatedStorage"):WaitForChild("Shared"):WaitForChild("Mining"))
		row = SharedMining.makeCore(kind, math.random(), math.random())
		if row and tutorial then
			-- The starter core is fixed Tier 1, grade I, so the bench cut always pays 12 Shards.
			row.tier = 1
			row.grade = 1
			row.gradeName = Config.gradeNames[1] or "I"
			row.label = "Tier 1 core (" .. row.gradeName .. ")"
		elseif row and type(forcedGrade) == "number" and forcedGrade == forcedGrade and forcedGrade ~= math.huge and forcedGrade ~= -math.huge and forcedGrade >= 1 then
			-- Pass 139: a seam shows its grade on the wall, so the core it drops must carry that grade. The
			-- numeral the player walked to is the numeral they get.
			-- Pass 149: the letter comes from Config, not from a second helper. A missing or old
			-- `Mining.gradeName` used to stop this block half way and leave the core wearing the random
			-- letter it was made with.
			row.grade = math.clamp(math.floor(forcedGrade), 1, #Config.gradeNames)
			row.gradeName = Config.gradeNames[row.grade]
			row.label = "Tier " .. row.tier .. " core (" .. row.gradeName .. ")"
		end
	end)
	if not row then
		local fallbackTier = if kind == "tier2" then 2 else 1
		row = { tier = fallbackTier, grade = 1, gradeName = "I", fromKind = kind, label = "Tier " .. fallbackTier .. " core (I)" }
	end

	local core = Instance.new("Part")
	core.Name = "GemCore"
	-- Pass 169: tag the core so the client juice banner finds it from a short list, not a whole tree scan.
	CollectionService:AddTag(core, "GemCore")
	-- Pass 146: the core says its own grade, so a seam on a map can be checked from outside and a player's
	-- core can never show a numeral that is not the one it pays.
	core:SetAttribute("GradeName", row.gradeName)
	core:SetAttribute("Grade", row.grade)
	core.Size = Vector3.new(1.2, 1.2, 1.2)
	core.Shape = Enum.PartType.Ball
	core.Color = rank
	core.Material = Enum.Material.Neon
	core.Anchored = true
	core.CanCollide = false
	core.CanQuery = false
	core.CFrame = at
	core.Parent = workspace:FindFirstChild("VillageCavern") or workspace
	-- it hops out and stays where it lands, so a player can walk onto it
	core:SetAttribute("Landing", true)
	TweenService:Create(core, TweenInfo.new(0.45, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), {
		CFrame = at * CFrame.new(0, 1.6, 1.4),
	}):Play()
	task.delay(0.5, function()
		if core.Parent then
			core:SetAttribute("Landing", false)
			local air = mineAir()
			if air then
				air.settle(core.Position, rank)
			end
		end
	end)
	local light = Instance.new("PointLight")
	light.Range = 14
	light.Brightness = 1.6
	light.Color = rank
	light.Parent = core
	local air = mineAir()
	if air then
		air.hum(core, tier, rank)
	end
	local h = Instance.new("Highlight")
	h.Name = "BibleRim"
	h.FillTransparency = 1
	h.OutlineColor = rank
	h.OutlineTransparency = 0.1
	h.Parent = core

	local taken = false

	local cutPrompt = Instance.new("ProximityPrompt")
	cutPrompt.Name = "CutPrompt"
	cutPrompt.ActionText = "Cut core"
	cutPrompt.ObjectText = "Loose core"
	cutPrompt.KeyboardKeyCode = Enum.KeyCode.E
	-- Pass 32 round 20: a non-number, non-string coreCutSeconds must not be passed to tonumber.
	if type(Config.coreCutSeconds) ~= "number" and type(Config.coreCutSeconds) ~= "string" then
		Config.coreCutSeconds = nil
	end
	-- Pass 24 round 10: a non-finite or negative core cut time must fall back to 2.0 s.
	local coreCutSeconds = tonumber(Config.coreCutSeconds) or 2.0
	if coreCutSeconds ~= coreCutSeconds or coreCutSeconds < 0 or math.abs(coreCutSeconds) == math.huge then
		coreCutSeconds = 2.0
	end
	cutPrompt.HoldDuration = coreCutSeconds
	cutPrompt.MaxActivationDistance = 12
	cutPrompt.RequiresLineOfSight = false
	cutPrompt.Parent = core

	local takePrompt = Instance.new("ProximityPrompt")
	takePrompt.Name = "TakePrompt"
	takePrompt.ActionText = "Take core"
	takePrompt.ObjectText = "Loose core"
	takePrompt.KeyboardKeyCode = Enum.KeyCode.Q
	takePrompt.HoldDuration = 0
	takePrompt.MaxActivationDistance = 12
	takePrompt.RequiresLineOfSight = false
	takePrompt.Parent = core

	cutPrompt.Triggered:Connect(function(who)
		if taken then return end
		taken = true
		-- Pass 7 round 8: a wallet error in payLooseCore must release the prompt instead of sticking it taken.
		local okCall, cutOk, line = pcall(payLooseCore, who, row)
		if not okCall then
			line = tostring(cutOk)
			cutOk = false
		end
		if not cutOk then
			print(string.format("[Mining] cut prompt refused for %s: %s", who.Name, tostring(line)))
			taken = false
			return
		end
		who:SetAttribute("BETA_Toast", line)
		print(string.format("[Mining] cut prompt fired by %s: %s", who.Name, line))
		-- Pass 130: the cut face glows for 6 s (Config.revealSeconds), then settles and goes
		-- Pass 24 round 11: non-finite or non-positive reveal and core lives must fall back to 6 s and 60 s.
		-- Pass 35 round 18: a non-number, non-string Config.revealSeconds must not be passed to tonumber.
		if type(Config.revealSeconds) ~= "number" and type(Config.revealSeconds) ~= "string" then
			Config.revealSeconds = nil
		end
		local glowSeconds = tonumber(Config.revealSeconds) or 6
		if glowSeconds ~= glowSeconds or glowSeconds <= 0 or glowSeconds > 3600 or math.abs(glowSeconds) == math.huge then
			glowSeconds = 6
		end
		cutPrompt.Enabled = false
		takePrompt.Enabled = false
		local blink = core:FindFirstChildOfClass("PointLight")
		if blink then
			TweenService:Create(blink, TweenInfo.new(0.25), { Brightness = 6, Range = 22 }):Play()
		end
		core.Material = Enum.Material.Neon
		core.Color = Color3.fromRGB(255, 236, 180)
		print(string.format("[Mining] cut face glows for %d s", glowSeconds))
		task.delay(glowSeconds, function()
			if not core.Parent then return end
			local light = core:FindFirstChildOfClass("PointLight")
			if light then
				TweenService:Create(light, TweenInfo.new(0.5), { Brightness = 0 }):Play()
			end
			TweenService:Create(core, TweenInfo.new(0.6), { Transparency = 1, Size = Vector3.new(0.2, 0.2, 0.2) }):Play()
			task.wait(0.7)
			if core.Parent then
				core:Destroy()
				print("[Mining] cut face settled, core gone")
			end
		end)
	end)

	takePrompt.Triggered:Connect(function(who)
		if taken then return end
		taken = true
		local Mining = sibling("MiningService")
		if not Mining then
			who:SetAttribute("BETA_Toast", "Cores are not kept in this place")
			print("[Mining] take prompt: no MiningService here, core dropped")
			core:Destroy()
			return
		end
					-- Pass 5 round 12: a failing addCores must not leave the take prompt stuck as taken.
			local addErr = nil
					local okAdd, held = pcall(function()
						local held = Mining.addCores(who, row)
						return held
					end)
			if not okAdd then
				addErr = held
				held = nil
			end
			if not held then
				taken = false
				-- Pass 9 round 18: a real addCores error is not a full bag; keep the prompt open with an error line.
				if addErr ~= nil then
					who:SetAttribute("BETA_Toast", "Could not take the core. Try again.")
					print(string.format("[Mining] take prompt failed by %s: %s", who.Name, tostring(addErr)))
					return
				end
				who:SetAttribute("BETA_Toast", string.format("Bag is full (%d cores). Cut a core at the bench.", Mining.CAPACITY or 0))
				print(string.format("[Mining] take prompt refused by %s: bag is full", who.Name))
				return
			end
			local line = string.format("Took %s, %d cores in the bag", tostring(row.label), held)
		who:SetAttribute("BETA_Toast", line)
		print(string.format("[Mining] take prompt fired by %s: %s", who.Name, line))
		pcall(function()
			local Guidance = sibling("Guidance")
			if Guidance and type(Guidance.coreTaken) == "function" then
				Guidance.coreTaken(who)
			end
		end)
		local remotes = game:GetService("ReplicatedStorage"):FindFirstChild("MineLifeRemotes")
		local pickup = remotes and remotes:FindFirstChild("Pickup")
		if pickup then
			pcall(function()
				pickup:FireClient(who, rank, tier)
			end)
		end
		core:Destroy()
	end)

	-- Pass 130: no pickup on touch. Walking into a core used to set `taken` and destroy it, so a held E that
	-- came after the touch did nothing at all. The two prompts are the only way to take a core now.
	core.Touched:Connect(function(other)
		if taken then return end
		local ch = other:FindFirstAncestorOfClass("Model")
		local hum = ch and ch:FindFirstChildOfClass("Humanoid")
		if not hum then return end
		local owner = Players:GetPlayerFromCharacter(ch)
		if not owner then return end
		owner:SetAttribute("BETA_Toast", "Loose core: E cuts it, Q takes it")
	end)
	-- ORE-DROPS.md: a revealed core lives 60 s
	-- Pass 35 round 19: a non-number, non-string Config.coreSeconds must not be passed to tonumber.
	if type(Config.coreSeconds) ~= "number" and type(Config.coreSeconds) ~= "string" then
		Config.coreSeconds = nil
	end
	local coreSeconds = tonumber(Config.coreSeconds) or 60
	if coreSeconds ~= coreSeconds or coreSeconds <= 0 or coreSeconds > 86400 or math.abs(coreSeconds) == math.huge then
		coreSeconds = 60
	end
	task.delay(coreSeconds, function()
		if core.Parent then
			print(string.format("[Mining] loose core gone after %d s", coreSeconds))
			core:Destroy()
		end
	end)
	return core, row
end

-- PASS 332: the 1-in-3 core drop rolls a seeded generator, separate from the shared math.random stream used
-- by chips, dust and the core's own tier/grade. Park-Miller (Lehmer): one step gives the next seed and a
-- number in [0, 1); a roll below Config.coreChance drops the core. The tutorial node still ignores the roll
-- because Config.nodes.tutorial.guaranteedCore is true.
local CORE_ROLL_SEED = 20261215
local CORE_SEED_MAX = 2147483647
-- os.time picks a fresh starting seed on each server; a headless run with no os.time keeps the base seed.
local seedNow = if os.time then os.time() else 0
local coreRollSeed = ((seedNow + CORE_ROLL_SEED) % (CORE_SEED_MAX - 1)) + 1

local function seededRoll(seed: number): (number, number)
	-- Pass 25 round 20: a non-finite seed must fall back to the base roll seed.
	if type(seed) ~= "number" or seed ~= seed or math.abs(seed) == math.huge then
		seed = CORE_ROLL_SEED
	end
	local x = math.floor(seed) % CORE_SEED_MAX
	if x <= 0 then
		x += CORE_SEED_MAX - 1
	end
	local nextSeed = (x * 16807) % CORE_SEED_MAX
	return (nextSeed - 1) / CORE_SEED_MAX, nextSeed
end

local function nextCoreRoll(): number
	local roll
	roll, coreRollSeed = seededRoll(coreRollSeed)
	return roll
end

local function popCore(seam: Model, player: Player, tier: string)
	-- PASS 332: one core in three breaks on a seeded roll. The tutorial node is the only guaranteed core, and
	-- a break with no core returns before the core, the CorePop event and the print, so nothing else changes.
	local kind = seam:GetAttribute("Kind")
	-- Pass 36 round 12: a non-table Config.nodes must not be indexed for the node definition.
	if Config.nodes ~= nil and type(Config.nodes) ~= "table" then
		Config.nodes = nil
	end
	local def = kind and Config.nodes and Config.nodes[kind] or nil
	local roll = nextCoreRoll()
	-- Pass 48 round 09: a non-number, NaN, infinite or out-of-range coreChance must not error the roll compare.
	if type(Config.coreChance) ~= "number" or Config.coreChance ~= Config.coreChance or math.abs(Config.coreChance) == math.huge or Config.coreChance < 0 or Config.coreChance > 1 then
		Config.coreChance = 1 / 3
	end
	if not (def and def.guaranteedCore) and roll >= Config.coreChance then
		return
	end
	local pivot = seam:GetPivot()
	-- Pass 146: a map node shows its grade as one roman letter (the owner's rule), the mine as a number.
	-- Both are turned into the same 1 to 5 before the core is made, so a seam on a map pays the same as a
	-- seam in the town.
	-- Pass 48 round 10: a non-table or empty gradeNames list must not be measured or indexed by popCore.
	if type(Config.gradeNames) ~= "table" or #Config.gradeNames < 1 then
		Config.gradeNames = { "I", "II", "III", "IV", "V" }
	end
	local shown = seam:GetAttribute("Grade")
	local forced = nil
	-- Pass 10 round 14: a NaN, negative or infinite grade must not poison the core grade.
	if type(shown) == "number" and shown == shown and shown ~= math.huge and shown ~= -math.huge and shown >= 1 then
		forced = math.clamp(math.floor(shown), 1, #Config.gradeNames)
	elseif type(shown) == "string" and shown ~= "" then
		forced = GradeLabel.number(shown)
	else
		-- a node with no letter at all still gets the number it carries, so the core is never random
		local number = seam:GetAttribute("GradeNumber")
		-- Pass 10 round 14: a NaN, negative or infinite grade number must not poison the core grade.
		if type(number) == "number" and number == number and number ~= math.huge and number ~= -math.huge and number >= 1 then
			forced = math.clamp(math.floor(number), 1, #Config.gradeNames)
		end
	end
	local core, coreRow = spawnCore(pivot * CFrame.new(0, 0.5, 1.2), player, tier, forced)
	-- The starter core keeps only the Take prompt, so the first-minute beat says TAKE.
	if kind == "tutorial" then
		local looseCut = core:FindFirstChild("CutPrompt")
		if looseCut then
			looseCut:Destroy()
		end
	end
	local Save = sibling("Save")
	if Save and type(Save.toast) == "function" and coreRow then
		pcall(Save.toast, player, "Found a " .. tostring(coreRow.label))
	end
	local remotes = game:GetService("ReplicatedStorage"):FindFirstChild("MineLifeRemotes")
	local pop = remotes and remotes:FindFirstChild("CorePop")
	-- Pass 5 round 14: a non-RemoteEvent child named CorePop must not error the break.
	if pop and not pop:IsA("RemoteEvent") then
		pop = nil
	end
	if pop then
		pop:FireAllClients(pivot.Position, RANK[TIER_RANK[tier] or "C"])
	end
	print("[Mining] core pops out for " .. player.Name .. ", cut prompt E, take prompt Q, " .. core.Name)
end

-- Play hook: reveal one loose core a few steps in front of the player, so the two prompts can be pressed.
function PhysicalMining.looseCore(player: Player, tier: string?)
	-- Pass 33 round 12: a non-Instance player must not be read for a character.
	if typeof(player) ~= "Instance" then
		return false, "no player"
	end
	local ch = player.Character
	-- Pass 42 rounds 5 and 6: a non-Instance character must not be read for its root.
	if ch and typeof(ch) ~= "Instance" then
		ch = nil
	end
	local root = ch and ch:FindFirstChild("HumanoidRootPart")
	if not root then
		return false, "no root"
	end
	-- Pass 24 round 12: a HumanoidRootPart that is not a BasePart must not be cast for its CFrame.
	if not root:IsA("BasePart") then
		return false, "no root"
	end
	-- Pass 24 round 13: a non-finite root CFrame must not drop a core at a NaN position.
	local rootCFrame = (root :: BasePart).CFrame
	local rootPos = rootCFrame.Position
	if rootPos.X ~= rootPos.X or rootPos.Y ~= rootPos.Y or rootPos.Z ~= rootPos.Z
		or math.abs(rootPos.X) == math.huge or math.abs(rootPos.Y) == math.huge or math.abs(rootPos.Z) == math.huge then
		return false, "root position is not finite"
	end
	local at = (root :: BasePart).CFrame * CFrame.new(0, -2.4, -5)
	local core = spawnCore(at, player, if type(tier) == "string" then tier else "timber")
	-- Pass 49 round 20: a missing core must not be indexed for its name.
	if not core or typeof(core) ~= "Instance" then
		return false, "no core"
	end
	return true, core.Name
end

-- Pass 146: a seam stands in BETA_Nodes (the mine's 52 outcrops) or in a map's own `HG_Ore_<map>` folder
-- (W02 and W03, six graded nodes each). Both are cut by the same strike and pay by the same table.
-- PASS 295: the folders come from `Shared/Seams`, the one finder for every model with a `SeamTier` attribute.
-- The mine keeps its outcrops under `VillageCavern/Tier_*`, so the old fixed list of `BETA_Nodes` and
-- `HG_Ore_*` found nothing here.
local function seamFolders(): { any }
	local Seams = require(game:GetService("ReplicatedStorage"):WaitForChild("Shared"):WaitForChild("Seams"))
	-- Pass 50 round 12: a missing or non-function folders reader must return an empty list.
	if type(Seams) ~= "table" or type(Seams.folders) ~= "function" then
		return {}
	end
	return Seams.folders()
end

-- The mine marks its outcrops `Cavern`; a map node carries a letter `Grade` (I to V) and no `Cavern`.
local function isSeam(m): boolean
	-- Pass 46 round 15: a non-Instance candidate must not call :IsA or read attributes.
	if typeof(m) ~= "Instance" then
		return false
	end
	if not m:IsA("Model") or m:GetAttribute("Spent") then
		return false
	end
	return m:GetAttribute("Cavern") == true or type(m:GetAttribute("Grade")) == "string" or m:GetAttribute("SeamTier") ~= nil
end

-- PASS 300: THE BOX WITHOUT THE CRACKS. `cracks` parents a `Cracks` folder to the seam at the hit point, so
-- `GetBoundingBox()` grew toward the player on every hit and the nearest point walked in until it reached him.
-- The box is measured from the seam's own parts, and the crack marks are left out.
local function seamBox(m: Model): (CFrame?, Vector3?)
	-- Pass 46 round 16: a non-Instance, non-table seam must not be walked for descendants.
	if type(m) ~= "table" and typeof(m) ~= "Instance" then
		return nil, nil
	end
	local min, max
	for _, d in ipairs(m:GetDescendants()) do
		if d:IsA("BasePart") and not (d.Parent and d.Parent.Name == "Cracks") then
			local function grow(p)
				if not min then
					min, max = p, p
				else
					min = Vector3.new(math.min(min.X, p.X), math.min(min.Y, p.Y), math.min(min.Z, p.Z))
					max = Vector3.new(math.max(max.X, p.X), math.max(max.Y, p.Y), math.max(max.Z, p.Z))
				end
			end
			-- Pass 6 round 3: same rotated-corner rule as Shared/Seams.seamBox.
			local cf = d.CFrame
			local half = d.Size * 0.5
			if cf and type(cf.PointToWorldSpace) == "function" then
				for sx = -1, 1, 2 do
					for sy = -1, 1, 2 do
						for sz = -1, 1, 2 do
							grow(cf:PointToWorldSpace(Vector3.new(half.X * sx, half.Y * sy, half.Z * sz)))
						end
					end
				end
			else
				grow(d.Position - half)
				grow(d.Position + half)
			end
		end
	end
	if not min or not max then
		return nil, nil
	end
	return CFrame.new((min + max) * 0.5), max - min
end

-- Returns the seam, its facing score, and why a blow was refused when it is nil. Silence is not allowed: the
-- caller prints this reason and puts it on the player as `HG_LastRefusal`.
local function nearestSeam(player: Player, dir: Vector3): (Model?, number, string, Vector3?)
	-- Pass 41 round 11: a non-Instance player must not be read for a character.
	if typeof(player) ~= "Instance" then
		return nil, 0, "no player", nil
	end
	-- Pass 41 round 05: a non-Vector3 aim must not be used for Dot.
	if typeof(dir) ~= "Vector3" then
		return nil, 0, "no aim", nil
	end
	local ch = player.Character
	-- Pass 42 rounds 5 and 6: a non-Instance character must not be read for its root.
	if ch and typeof(ch) ~= "Instance" then
		ch = nil
	end
	local root = ch and ch:FindFirstChild("HumanoidRootPart")
	if not root then return nil, 0, "no character to swing from", nil end
	-- Pass 24 round 8: a non-BasePart or non-finite root must not feed the seam distance scan.
	if not root:IsA("BasePart") then return nil, 0, "no character to swing from", nil end
	local folders = seamFolders()
	-- Pass 48 round 11: a non-table folder list must not be measured for length.
	if type(folders) ~= "table" then
		folders = {}
	end
	if #folders == 0 then return nil, 0, "no seam in this place: no model carries a SeamTier attribute", nil end
	local Seams = require(game:GetService("ReplicatedStorage"):WaitForChild("Shared"):WaitForChild("Seams"))
	local eye = root.Position
	if eye.X ~= eye.X or eye.Y ~= eye.Y or eye.Z ~= eye.Z
		or math.abs(eye.X) == math.huge or math.abs(eye.Y) == math.huge or math.abs(eye.Z) == math.huge then
		return nil, 0, "character position is not finite", nil
	end
	local best, bestScore, bestFace = nil, -1, nil
	local nearestName, nearestD, seen = nil, math.huge, 0
	for _, folder in ipairs(folders) do
		-- Pass 50 round 13: a non-Instance folder entry must be skipped before GetChildren.
		if typeof(folder) ~= "Instance" then
			continue
		end
		for _, m in ipairs(folder:GetChildren()) do
			if isSeam(m) then
				seen += 1
				-- PASS 297: the distance is to the nearest point on the seam's surface, not to its pivot. A seam's
				-- pivot can sit far from the face a player stands at, so the pivot test refused a blow that was
				-- 4.55 studs from the rock.
				local pos = m:GetPivot().Position
				local okBox, box, size = pcall(seamBox, m)
				if okBox and box and size then
					-- Pass 48 round 12: a non-function closestOnBox must not error the seam scan.
					if type(Seams.closestOnBox) == "function" then
						pos = Seams.closestOnBox(box, size, eye)
					else
						pos = box.Position
					end
				end
				local delta = pos - eye
				local d = delta.Magnitude
				if d < nearestD then
					nearestName, nearestD = m.Name, d
				end
				if d <= REACH then
					local facing = if d > 0.1 then delta.Unit:Dot(dir) else 1
					if PickaxeHit.inRange(d, facing, REACH) and facing > bestScore then
						-- PASS 300: the point the blow lands on comes back with the seam. It is the nearest point on the
						-- seam's own box, so the chips, the cracks and the dust land on the face the player sees.
						best, bestScore, bestFace = m, facing, pos
					end
				end
			end
		end
	end
	if best then
		return best, bestScore, "", bestFace
	end
	if seen == 0 then
		return nil, 0, "no seam is tagged for a strike: a seam needs Cavern true or a string Grade, and must not be Spent", nil
	end
	if nearestD > REACH then
		-- Pass 336: two decimals so a 13.01 reach refusal reads 13.01, not 13.0 next to reach is 13.
		-- Pass 337: if two decimals would round a refused distance down to the reach itself
		-- (13.004 -> 13.00), add decimals until the printed number is above reach.
		local shown = string.format("%.2f", nearestD)
		for decimals = 3, 9 do
			if (tonumber(shown) or 0) > REACH then
				break
			end
			shown = string.format("%." .. decimals .. "f", nearestD)
		end
		return nil, 0, string.format("nearest seam %s is %s studs away, reach is %d", tostring(nearestName), shown, REACH), nil
	end
	return nil, 0, string.format("nearest seam %s is behind the swing, %.1f studs away", tostring(nearestName), nearestD), nil
end

-- A refused blow says why, once, in one line, and leaves the reason on the player for a probe to read.
local function refuse(player: Player, why: string): boolean
	-- Pass 46 round 17: a non-Instance player must not be read for attributes or its name.
	if typeof(player) ~= "Instance" then
		return false
	end
	player:SetAttribute("HG_LastRefusal", why)
	print(string.format("[Mining] %s refused: %s", player.Name, why))
	return false
end
-- PASS 304: ore nodes in Workspace.HG_Ores take the same click and go to OreRevamp.hit.
local oreFolderCache = nil
local function oreFolder()
	if oreFolderCache and oreFolderCache.Parent then
		return oreFolderCache
	end
	oreFolderCache = workspace:FindFirstChild("HG_Ores")
	return oreFolderCache
end
local oreModuleCache = nil
local function oreModule()
	if oreModuleCache ~= nil then
		return oreModuleCache or nil
	end
	local leaf = game:GetService("ServerScriptService"):FindFirstChild("OreRevamp")
	local ok, module = false, nil
	if leaf and leaf:IsA("ModuleScript") then
		ok, module = pcall(require, leaf)
	end
	oreModuleCache = if ok and type(module) == "table" then module else false
	return oreModuleCache or nil
end
local function oreNodeNear(player: Player, dir: Vector3): (Model?, Vector3?)
	-- Pass 41 round 06: a non-Instance player must not be read for a character.
	if typeof(player) ~= "Instance" then
		return nil, nil
	end
	local folder = oreFolder()
	local ch = player.Character
	-- Pass 42 rounds 5 and 6: a non-Instance character must not be read for its root.
	if ch and typeof(ch) ~= "Instance" then
		ch = nil
	end
	local root = ch and ch:FindFirstChild("HumanoidRootPart")
	if not folder or not root then
		return nil, nil
	end
	-- Pass 24 round 9: a non-BasePart or non-finite ore root must not feed the arc scan.
	if not root:IsA("BasePart") then
		return nil, nil
	end
	local eye = (root :: BasePart).Position
	if eye.X ~= eye.X or eye.Y ~= eye.Y or eye.Z ~= eye.Z
		or math.abs(eye.X) == math.huge or math.abs(eye.Y) == math.huge or math.abs(eye.Z) == math.huge then
		return nil, nil
	end
	local best, bestScore, bestFace = nil, -1, nil
	for _, m in ipairs(folder:GetChildren()) do
		if m:IsA("Model") and not m:GetAttribute("Spent") then
			local t = m:FindFirstChild("Trigger")
			if t and t:IsA("BasePart") then
				local delta = t.Position - eye
				local d = delta.Magnitude
				if d <= REACH then
					local facing = if d > 0.1 then delta.Unit:Dot(dir) else 1
					-- Pass 5 round 11: ore nodes use the same PickaxeHit arc rule as seams.
					if PickaxeHit.inRange(d, facing, REACH) and facing > bestScore then
						best, bestScore, bestFace = m, facing, t.Position
					end
				end
			end
		end
	end
	return best, bestFace
end

function PhysicalMining.strike(player: Player, dir: Vector3?, expected: Instance?)
	-- Pass 33 round 13: a non-Instance player must not reach refuser or character reads.
	if typeof(player) ~= "Instance" then
		return false
	end
	-- Master's rule: a bare hand does nothing without a pickaxe in hand.
	local hasPickaxe = pickaxeInHand(player) ~= nil
	if not hasPickaxe then
		return refuse(player, "a bare hand cannot cut a seam; hold a pickaxe")
	end
	-- Pass 4 round 1: a dead body cannot cut a seam.
	local body = player.Character
	-- Pass 42 round 7: a non-Instance body must not be walked for a Humanoid.
	if body ~= nil and typeof(body) ~= "Instance" then
		body = nil
	end
	local bodyHum = body and body:FindFirstChildOfClass("Humanoid")
	if bodyHum and type(bodyHum.Health) == "number" and bodyHum.Health <= 0 then
		return refuse(player, "a dead hand cannot cut a seam")
	end
	-- Pass 10 round 16: NaN health cannot cut a seam.
	if bodyHum and type(bodyHum.Health) == "number" and not (bodyHum.Health > 0) then
		return refuse(player, "a dead hand cannot cut a seam")
	end
	-- Pass 22 round 10: a non-number or infinite Health body cannot cut a seam.
	if bodyHum then
		-- Pass 32 round 17: a non-number, non-string Health must not be passed to tonumber.
		if type(bodyHum.Health) ~= "number" and type(bodyHum.Health) ~= "string" then
			return refuse(player, "a dead hand cannot cut a seam")
		end
		local strikeHealth = tonumber(bodyHum.Health)
		if not strikeHealth or strikeHealth ~= strikeHealth or math.abs(strikeHealth) == math.huge then
			return refuse(player, "a dead hand cannot cut a seam")
		end
	end
	-- Pass 6 round 3: a seated or ragdolled body cannot cut a seam.
	if bodyHum and (bodyHum.Sit == true or bodyHum.PlatformStand == true) then
		return refuse(player, "a seated or ragdolled hand cannot cut a seam")
	end
	-- Pass 7 round 7: a new body after respawn must not wait out the old life's swing clock.
	local bodyChar = player.Character
	if lastChar[player] ~= bodyChar then
		lastChar[player] = bodyChar
		lastSwing[player] = nil
	end
	local tool, pick = toolOf(player)
	local now = os.clock()
	-- Pass 336: no last swing means no cooldown. A fresh server starts os.clock() near 0, so
	-- `lastSwing[player] or 0` refused the very first swing for the first tool.gap seconds.
	local last = lastSwing[player]
	if last and now - last < tool.gap then
		local since = now - last
		return refuse(player, string.format("the pick is still on cooldown, %.2f s of %.2f s left", tool.gap - since, tool.gap))
	end
	local aim = dir
	-- Pass 9 round 19: a non-Vector3 remote aim must not error at .Magnitude.
	if typeof(aim) ~= "Vector3" then
		aim = nil
	end
	if not aim or aim.Magnitude < 0.1 then
		local ch = player.Character
		-- Pass 42 round 8: a non-Instance character must not be read for its root.
		if ch and typeof(ch) ~= "Instance" then
			ch = nil
		end
		local root = ch and ch:FindFirstChild("HumanoidRootPart")
		-- Pass 25 round 16: a non-BasePart root must not be cast for its look vector.
		if root and not root:IsA("BasePart") then
			root = nil
		end
		aim = if root then (root :: BasePart).CFrame.LookVector else Vector3.new(0, 0, -1)
	end
	-- Pass 9 round 19: NaN components defeat Magnitude < 0.1; sanitize before Unit.
	if aim.X ~= aim.X or aim.Y ~= aim.Y or aim.Z ~= aim.Z or aim.Magnitude < 0.1 then
		local nanCh = player.Character
		-- Pass 42 round 9: a non-Instance character must not be read for its root.
		if nanCh ~= nil and typeof(nanCh) ~= "Instance" then
			nanCh = nil
		end
		local root = nanCh and nanCh:FindFirstChild("HumanoidRootPart")
		-- Pass 25 round 16: a non-BasePart root must not be cast for its look vector.
		if root and not root:IsA("BasePart") then
			root = nil
		end
		local look = root and (root :: BasePart).CFrame.LookVector
		if typeof(look) == "Vector3" and look.X == look.X and look.Y == look.Y and look.Z == look.Z and look.Magnitude >= 0.1 then
			aim = look
		else
			aim = Vector3.new(0, 0, -1)
		end
	end
	-- Pass 10 round 9: an infinite aim from a remote or root look vector must fall back before Unit.
	if aim.X == math.huge or aim.X == -math.huge or aim.Y == math.huge or aim.Y == -math.huge or aim.Z == math.huge or aim.Z == -math.huge then
		aim = Vector3.new(0, 0, -1)
	end
	aim = aim.Unit
	local readyAt = workspace:GetServerTimeNow() + tool.gap
	local oreNode, oreFace = oreNodeNear(player, aim)
	if oreNode then
		if expected and oreNode ~= expected then return false end
		-- Place sparks on the near face before a finishing hit hides the rock.
		-- Only the visual point changes. The server has already picked the target.
		local rock = oreNode:FindFirstChild(oreNode.Name .. "_Rock")
		local miner = player.Character and player.Character:FindFirstChild("HumanoidRootPart")
		if rock and rock:IsA("BasePart") and miner and miner:IsA("BasePart") then
			local params = RaycastParams.new()
			params.FilterType = Enum.RaycastFilterType.Include
			params.FilterDescendantsInstances = {rock}
			local contact = workspace:Raycast(miner.Position,(rock.Position-miner.Position)*1.25,params)
			if contact then oreFace = contact.Position + contact.Normal*.24 end
		end
		local beforeHP = oreNode:GetAttribute("OreHP")
		local Ore = oreModule()
		local landed = false
		if Ore and type(Ore.hit) == "function" then
			local okHit, answer = pcall(Ore.hit, player, oreNode)
			landed = okHit and answer == true
		end
		if not landed then
			return refuse(player, string.format("the ore node %s took no hit (pick too low, too far, or spent)", oreNode.Name))
		end
		lastSwing[player] = now
		player:SetAttribute("HG_LastRefusal", nil)
		player:SetAttribute("Mine_SwingAt", now)
		player:SetAttribute("Mine_HitWall", workspace:GetServerTimeNow())
		local face = oreFace or oreNode:GetPivot().Position
		local tint = oreNode:GetAttribute("BreakTint")
		dust(face, if typeof(tint) == "Color3" then tint else RANK.C)
		local air = mineAir()
		if air then
			air.hit(face, "village", tint)
		else
			sound(oreNode, face, "village")
		end
		local remotes = game:GetService("ReplicatedStorage"):FindFirstChild("MineLifeRemotes")
		local fx = remotes and remotes:FindFirstChild("Impact")
		if fx and not fx:IsA("RemoteEvent") then
			fx = nil
		end
		if fx then
			local hitColour = if typeof(tint) == "Color3" then tint else tool.trail
			-- Use the same rounding as the meter, including the last fractional point.
			local afterHP = oreNode:GetAttribute("OreHP")
			local lostHP = if type(beforeHP) == "number" and type(afterHP) == "number"
				then math.max(0, math.ceil(beforeHP - 1e-6) - math.ceil(afterHP - 1e-6)) else nil
			fx:FireClient(player, face, "ore", hitColour, oreNode:GetAttribute("Spent") == true, oreNode, lostHP)
			if Players and Players.GetPlayers then
				for _, other in ipairs(Players:GetPlayers()) do
					if other ~= player then
						fx:FireClient(other, face, "ore", hitColour, oreNode:GetAttribute("Spent") == true, oreNode, lostHP)
					end
				end
			end
		end
		local nd = player.Character
		-- Pass 42 round 10: a non-Instance character must not be read for its root.
		if nd ~= nil and typeof(nd) ~= "Instance" then
			nd = nil
		end
		local ndRoot = nd and nd:FindFirstChild("HumanoidRootPart")
		if ndRoot then
			pcall(function()
				(ndRoot :: BasePart).AssemblyLinearVelocity = (ndRoot :: BasePart).AssemblyLinearVelocity - aim * 4
			end)
		end
		hitsByTier.ore = (hitsByTier.ore or 0) + 1
		print(string.format("[Mining] %s swing at ore node %s, pick=%d, spent=%s", player.Name, oreNode.Name, pick, tostring(oreNode:GetAttribute("Spent"))))
		return true, oreNode, readyAt
	end
	local seam, _score, why, seamFace = nearestSeam(player, aim)
	if expected and seam ~= expected then return false end
	if not seam then
		return refuse(player, string.format("%s (aim %.2f,%.2f,%.2f)", why, aim.X, aim.Y, aim.Z))
	end
	-- The only seam refusal is the tier requirement: a seam that needs a pick level the player has not got.
	-- Pass 39 round 8: a non-number, non-string Pick attribute must not be passed to tonumber.
	local rawPick = seam:GetAttribute("Pick")
	if type(rawPick) ~= "number" and type(rawPick) ~= "string" then
		seam:SetAttribute("Pick", nil)
	end
	local need = tonumber(seam:GetAttribute("Pick")) or 1
	-- Pass 6 round 20: a NaN or negative Pick requirement must fall back to 1.
	if type(need) ~= "number" or not (need >= 1) then
		need = 1
	end
	-- Pass 23 round 18: an infinite Pick requirement must fall back to 1.
	if need == math.huge then
		need = 1
	end
	need = math.max(1, math.floor(need))
	-- Pickaxe progression: a deeper seam tier and a higher grade raise the pick the seam needs,
	-- even when a seam row still carries Pick 1. Dark needs Stone, Vault needs Copper, and grade
	-- III/IV/V need Copper/Iron/Gold through Config.economy.pickByGrade.
	local seamTierId = seam:GetAttribute("SeamTier")
	if type(seamTierId) == "string" then
		local tierNeed = if seamTierId == "vault" then 3 elseif seamTierId == "dark" then 2 else 1
		need = math.max(need, tierNeed)
	end
	local rawGrade = seam:GetAttribute("GradeNumber")
	if rawGrade == nil then
		rawGrade = seam:GetAttribute("Grade")
	end
	local seamGradeNo = tonumber(rawGrade)
	local gradePicks = if type(Config) == "table" and type(Config.economy) == "table" then Config.economy.pickByGrade else nil
	if seamGradeNo and seamGradeNo == seamGradeNo and math.abs(seamGradeNo) ~= math.huge and type(gradePicks) == "table" and #gradePicks > 0 then
		local g = math.clamp(math.floor(seamGradeNo), 1, #gradePicks)
		local gradeNeed = tonumber(gradePicks[g])
		if gradeNeed and gradeNeed == gradeNeed and gradeNeed >= 1 and gradeNeed ~= math.huge then
			need = math.max(need, math.floor(gradeNeed))
		end
	end
	local tierPick = math.max(1, math.floor(pick))
	if not PickaxeHit.powerMeets(tierPick, need) then
		-- Pass 50 round 14: a non-table Config must not be indexed for the seam refusal line.
		if type(Config) ~= "table" then
			Config = {}
		end
		-- Pass 50 round 15: a non-table Config.picks must not be indexed for the seam refusal line.
		if type(Config.picks) ~= "table" then
			Config.picks = {}
		end
		local line = string.format("This seam needs a %s.", Config.picks[need] or "better pick")
		-- Pass 336: tiers 4 and 7 start with a vowel sound (Iron, Obsidian), so the article is "an".
		local picked = Config.picks[need]
		if picked and (string.sub(picked, 1, 1) == "I" or string.sub(picked, 1, 1) == "O") then
			line = string.format("This seam needs an %s.", picked)
		end
		local Save = sibling("Save")
		if Save and Save.toast then
			pcall(Save.toast, player, line)
		end
		return refuse(player, line)
	end
	lastSwing[player] = now
	player:SetAttribute("HG_LastRefusal", nil)
	-- Pass 91: the strike tells the client it landed, so the arm and the pickaxe swing with the real blow.
	-- Pass 136: this call is now made from the swing's impact marker, so the damage, the sound and the dust
	-- all land on the contact pose. Mine_HitWall pins the moment on the shared clock for the proof.
	player:SetAttribute("Mine_SwingAt", now)
	player:SetAttribute("Mine_HitWall", workspace:GetServerTimeNow())

	local tier = seam:GetAttribute("SeamTier") or "timber"
	if type(tier) ~= "string" then
		tier = "timber"
	end
	local needed = seam:GetAttribute("Hits") or 4
	-- Pass 5 round 9: NaN or a negative Hits count must fall back to 4, not block the break.
	if type(needed) ~= "number" or not (needed >= 1) then
		needed = 4
	end
	-- Pass 10 round 15: a fractional Hits attribute must floor before the hit math.
	needed = math.floor(needed)
	-- Pass 23 round 16 / 19 round 14: an infinite Hits count must fall back to 4, not block the break.
	if needed == math.huge then
		needed = 4
	end
	local hits = seam:GetAttribute("MineStr") or 0
	-- Pass 5 round 10: NaN or a negative MineStr must reset to 0 before the hit math.
	if type(hits) ~= "number" or not (hits >= 0) then
		hits = 0
	end
	-- Pass 10 round 15: a fractional MineStr attribute must floor before hits += 1.
	hits = math.floor(hits)
	-- Pass 23 round 17 / 19 round 15: an infinite MineStr count must reset to 0, not break the seam at once.
	if hits == math.huge then
		hits = 0
	end
		local points = 1
		-- Pickaxe progression: each pair of rungs takes more off a seam per blow. Wood takes 1;
		-- Stone takes a heavy second blow; Copper/Iron take 2; Gold/Crystal 3; Obsidian/Uranium 4.
		-- The old third-blow power hit stays for long seams and ore nodes, and the even-hit power
		-- hit makes Stone break a 3-hit seam in 2 swings instead of 3.
		local progression = 1
		if hasPickaxe then
			if pick >= 3 then
				points = 2
			end
			progression = 1 + math.floor((math.clamp(pick, 1, 8) - 1) / 2)
		end
		hits += progression
		if hasPickaxe and pick >= 2 and hits % 3 == 0 then
			hits += 1
			points = 2
		end
		if hasPickaxe and pick >= 2 and hits % 2 == 0 then
			hits += 1
			points = 2
		end
		hits = math.min(hits, needed)
		seam:SetAttribute("MineStr", hits)
		-- Pass 3 round 11: record what this strike took. On a 4-hit seam the power blow clamps MineStr to 4,
		-- so a client reading only MineStr cannot tell it was the third-hit power blow.
		seam:SetAttribute("LastHitPoints", points)
	local stage = math.clamp(hits, 0, 3)
	seam:SetAttribute("Stage", stage)
	-- Pass 8 round 15: publish the ore-node DamageStage contract beside Stage.
	seam:SetAttribute("DamageStage", stage)
	seam:SetAttribute("StageName", STAGES[stage + 1])
	-- Pass 3 round 4: capture the seam's fresh look before the first chip hides a shard, so a regrow
	-- can restore every part's own transparency, collision and colour.
	local Mining = sibling("MiningService")
	if Mining and type(Mining.remember) == "function" then
		pcall(Mining.remember, seam)
	end

	-- PASS 300: THE HIT POINT IS ON THE FACE, NOT INSIDE THE ROCK. This was `seam:GetPivot().Position + aim *
	-- 1.1`, and a seam's pivot is the centre of its box: on a 4 x 4 x 4 seam the point sat 1.1 studs inside the
	-- rock, so the chips and the cracks were drawn where nobody could see them. `nearestSeam` now returns the
	-- nearest point on the seam's own box, and the old point stays only as a fallback.
	local faceIn = seamFace or (seam:GetPivot().Position + aim * 1.1)
	-- PASS 301: THE CHIPS SPAWN OUTSIDE THE ROCK. The face point sits on the seam's box and a chip is 0.13 to 0.30
	-- studs across, so half of every chip was inside the geode. The point moves 0.4 studs out along the face
	-- normal, which is the aim reversed: the player's side of the face.
	local face = faceIn - aim * 0.4
	print(string.format("[Mining] hit point %.2f,%.2f,%.2f -> %.2f,%.2f,%.2f (0.4 out along the face normal)",
		faceIn.X, faceIn.Y, faceIn.Z, face.X, face.Y, face.Z))
	cracks(seam, stage, face, aim)
	-- the dust takes the seam's own break tint, so a timber hit is not stone grey
	local tint = seam:GetAttribute("BreakTint")
	dust(face, if typeof(tint) == "Color3" then tint else RANK[TIER_RANK[tier] or "C"])
	loseShard(seam)
	debris(seam, tier, RANK[TIER_RANK[tier] or "C"], if tier == "dark" then 5 else 4, face)
	local air = mineAir()
	if air then
		air.hit(face, tier, seam:GetAttribute("BreakTint"))
	else
		sound(seam, face, tier)
	end
	hitsByTier[tier] = (hitsByTier[tier] or 0) + 1

	-- a small nudge back, and the break gets 60 ms of hit-stop on the client
	local ch = player.Character
	-- Pass 42 rounds 5 and 6: a non-Instance character must not be read for its root.
	if ch and typeof(ch) ~= "Instance" then
		ch = nil
	end
	local root = ch and ch:FindFirstChild("HumanoidRootPart")
	if root then
		pcall(function()
			(root :: BasePart).AssemblyLinearVelocity = (root :: BasePart).AssemblyLinearVelocity - aim * 4
		end)
	end
	local remotes = game:GetService("ReplicatedStorage"):FindFirstChild("MineLifeRemotes")
	local fx = remotes and remotes:FindFirstChild("Impact")
	-- Pass 5 round 13: a non-RemoteEvent child named Impact must not error the strike.
	if fx and not fx:IsA("RemoteEvent") then
		fx = nil
	end
	if fx and hasPickaxe then
		fx:FireClient(player, face, tier, tool.trail, false)
		-- Pass 8 round 14: other clients near the seam also see the hit juice; never the break wallet pop.
		-- Guard the service so headless tests without a Players service still run the strike.
		if Players and Players.GetPlayers then
			for _, other in ipairs(Players:GetPlayers()) do
				if other ~= player then
					fx:FireClient(other, face, tier, tool.trail, false)
				end
			end
		end
	end

	-- the real hit path, so Shards, cores and the card are untouched
	local MiningService = sibling("MiningService")
	local ok = false
	if MiningService then
		ok = pcall(function()
			-- quiet: PhysicalMining pays the seam and owns the loose core, so the legacy prompt path must not add one.
			MiningService._hit(player, seam, true)
		end)
	end
	if not ok then
		-- no service: flip it ourselves so the cavern Shards listener still pays
		if hits >= needed then
			seam:SetAttribute("Spent", true)
		end
	end

	print(string.format("[Mining] %s swing %d/%d stage=%s tier=%s pick=%d target=%s at %.1f,%.1f,%.1f",
		player.Name, hits, needed, STAGES[stage + 1], tier, pick, seam.Name,
		seam:GetPivot().Position.X, seam:GetPivot().Position.Y, seam:GetPivot().Position.Z))

	-- the tool on the best equipped Mica Vale adds its Shards on every landed hit
	pcall(function()
		local GirlGear = sibling("GirlGear")
		local DeepWell = sibling("DeepWell")
		if not GirlGear or not DeepWell then
			return
		end
		local bonus = GirlGear.dustOnHit(player)
		if bonus > 0 then
			DeepWell.addDust(player, bonus)
		end
	end)

	-- a physical break pays exactly what the prompt break paid
	if hits >= needed and not seam:GetAttribute("PaidDust") then
		seam:SetAttribute("PaidDust", true)
		pcall(function()
			local GirlGear = sibling("GirlGear")
			if GirlGear then
				GirlGear.dropFromSeam(player, tier)
			end
		end)
		pcall(function()
			if seam:GetAttribute("Rush") then
				local SeamRush = sibling("SeamRush")
				if not SeamRush then
					print("[Shards] no SeamRush here, rush seam pays nothing")
					return
				end
				SeamRush.paid(player, seam)
				return
			end
			local DeepWell = sibling("DeepWell")
			if not DeepWell then
				print("[Shards] no DeepWell here, so no Shards are banked (the seam still breaks)")
				return
			end
			local Cavern = sibling("VillageCavern")
			local amount = (Cavern and Cavern.DUST_BY_TIER and Cavern.DUST_BY_TIER[tier])
				or Config.economy.shardsPerSeam
				or 5
			local total = DeepWell.addDust(player, amount)
			print(string.format("[Shards] seam %s paid %d, Shards now %d", seam.Name, amount, total))
			pcall(function()
				local Guidance = sibling("Guidance")
				if Guidance then
					Guidance.seamBroke(player, tier)
				end
			end)
		end)
	end

	if hits >= needed then
		if not brokeThis[seam] then
			brokeThis[seam] = true
			local rank = RANK[TIER_RANK[tier] or "C"]
			collapse(seam, tier, rank)
			breakSound(seam, tier)
			popCore(seam, player, tier)
			if fx and hasPickaxe then
				fx:FireClient(player, face, tier, tool.trail, true)
			end
			print(string.format("[Mining] seam broke in %d hits, stage=%s, tier=%s", hits, STAGES[4], tier))
			task.wait(0.5)
			brokeThis[seam] = nil
		end
	end
	return true, seam, readyAt
end

-- PASS 335: ITEM 6 - MAKE THE PREPLACED STARTER ROCK A SEAM. The rock model (BETA_Nodes.StarterRock)
-- and the live guide step already exist; this function never builds, clones, moves or destroys a part. It
-- fills only the seam attributes the strike needs: Cavern, Kind tutorial (guaranteed core), SeamTier when
-- missing, Hits 3, Pick 1, Grade I when missing, and a clean unspent state. On the third strike the existing
-- break path pays the seam Shards and calls Guidance.seamBroke, which pays the first guide reward.
local function ensureStarterRock(): boolean
	-- One preplaced model only: this is not the seam finder (that is Shared/Seams), so the folder name is a
	-- named constant here and no fixed folder list is rebuilt.
	local starterFolder = "BETA_Nodes"
	local nodes = workspace:FindFirstChild(starterFolder)
	local rock = nodes and nodes:FindFirstChild("StarterRock")
	if not rock or not rock:IsA("Model") then
		print("[Mining] starter rock: no workspace.BETA_Nodes.StarterRock, nothing to register (no rock is rebuilt here)")
		return false
	end
	local changed = {}
	local function setAttr(name: string, value: any)
		if rock:GetAttribute(name) ~= value then
			rock:SetAttribute(name, value)
			table.insert(changed, name .. "=" .. tostring(value))
		end
	end
	setAttr("Cavern", true)
	if rock:GetAttribute("SeamTier") == nil then
		setAttr("SeamTier", "tutorial")
	end
	setAttr("Kind", "tutorial")
	setAttr("Hits", 3)
	setAttr("Pick", 1)
	local regrow = 5
	-- Pass 20 round 18: a non-number, NaN or non-positive tutorial regrow must fall back to 5 seconds.
	-- Pass 36 round 11: malformed Config.nodes, tutorial or regrow must not error indexing or tonumber.
	if Config.nodes ~= nil and type(Config.nodes) ~= "table" then
		Config.nodes = nil
	end
	if Config.nodes and Config.nodes.tutorial ~= nil and type(Config.nodes.tutorial) ~= "table" then
		Config.nodes.tutorial = nil
	end
	if Config.nodes and Config.nodes.tutorial and type(Config.nodes.tutorial.regrow) ~= "number" and type(Config.nodes.tutorial.regrow) ~= "string" then
		Config.nodes.tutorial.regrow = nil
	end
	local configured = tonumber(Config.nodes and Config.nodes.tutorial and Config.nodes.tutorial.regrow)
	if configured and configured == configured and configured > 0 and math.abs(configured) ~= math.huge then
		regrow = configured
	end
	setAttr("Regrow", regrow)
	if rock:GetAttribute("Grade") == nil then
		setAttr("Grade", "I")
	end
	if rock:GetAttribute("GradeName") == nil then
		setAttr("GradeName", "I")
	end
	setAttr("Spent", false)
	setAttr("MineStr", 0)
	setAttr("Stage", 0)
	-- Pass 8 round 17: a reset starter rock clears the ore-node DamageStage contract too.
	setAttr("DamageStage", 0)
	setAttr("StageName", "INTACT")
	if rock:GetAttribute("PaidDust") ~= nil then
		rock:SetAttribute("PaidDust", nil)
		table.insert(changed, "PaidDust=nil")
	end
	-- Pass 5 round 8: a reset starter rock must not keep old crack marks or the last hit count.
	local oldCracks = rock:FindFirstChild("Cracks")
	if oldCracks then
		oldCracks.Parent = nil
		table.insert(changed, "Cracks=nil")
	end
	if rock:GetAttribute("LastHitPoints") ~= nil then
		rock:SetAttribute("LastHitPoints", nil)
		table.insert(changed, "LastHitPoints=nil")
	end
	if rock.PrimaryPart == nil then
		local body = rock:FindFirstChild("Body")
		if body and body:IsA("BasePart") then
			rock.PrimaryPart = body
			table.insert(changed, "PrimaryPart=Body")
		end
	end
	local detail = if #changed > 0 then " (" .. table.concat(changed, ", ") .. ")" else " (already set)"
	print("[Mining] starter rock ready" .. detail)
	return true
end
PhysicalMining.ensureStarterRock = ensureStarterRock

-- The remotes exist from boot, and again whenever the folder is rebuilt, so the client never waits for one.
local started = false

function PhysicalMining.start()
	-- Pass 4 round 16: a second start must not connect the folder watcher twice.
	if started then
		return "PhysicalMining already started"
	end
	started = true
	ensurePool()
	bindSwing()
	ensureStarterRock()
	game:GetService("ReplicatedStorage").ChildAdded:Connect(function(child)
		if child.Name == "MineLifeRemotes" then
			bindSwing()
		end
	end)
	return true
end

bindSwing()
-- Run at load as well: the starter rock can be registered before anything calls start().
ensureStarterRock()

-- Pass 1 round 13: drop the per-player swing clock when a player leaves so the map cannot grow.
if Players then
	Players.PlayerRemoving:Connect(function(leaving)
		lastSwing[leaving] = nil
		lastChar[leaving] = nil
	end)
end

function PhysicalMining.hitsByTier()
	local out = {}
	for k, v in pairs(hitsByTier) do
		table.insert(out, k .. "=" .. v)
	end
	table.sort(out)
	return table.concat(out, " ")
end

function PhysicalMining.report(seam: Model?): string
	-- Pass 39 round 10: a non-Instance seam must not be read for attributes or its name.
	if seam and typeof(seam) ~= "Instance" then
		seam = nil
	end
	if seam then
		local hits = seam:GetAttribute("MineStr") or 0
		local needed = seam:GetAttribute("Hits") or 4
		-- Pass 39 round 9: a non-number, non-string Stage attribute must not be passed to tonumber.
		local rawStage = seam:GetAttribute("Stage")
		if type(rawStage) ~= "number" and type(rawStage) ~= "string" then
			seam:SetAttribute("Stage", nil)
		end
		local stage = tonumber(seam:GetAttribute("Stage")) or 0
		-- Pass 22 round 11: a NaN or infinite Stage must not become a NaN table index.
		if stage ~= stage or math.abs(stage) == math.huge then
			stage = 0
		end
		-- Pass 24 round 19: a fractional Stage attribute must floor to its whole stage label.
		stage = math.floor(stage)
		-- Pass 33 round 11: a negative or past-end Stage must clamp to a real stage label.
		if stage < 0 then
			stage = 0
		end
		if stage > #STAGES - 1 then
			stage = #STAGES - 1
		end
		return string.format("%s hits=%s/%s stage=%s", seam.Name, tostring(hits), tostring(needed), STAGES[stage + 1] or "?")
	end
	return "hits by tier: " .. PhysicalMining.hitsByTier()
end

return PhysicalMining
