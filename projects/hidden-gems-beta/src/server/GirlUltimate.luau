--!nonstrict
-- ServerScriptService/BetaServer/GirlUltimate
-- Pass 148: the ultimate, wired end to end for three girls, one from Ember, one from Tide and one from Umbra.
--
-- The contract is `Shared/Ultimate`: all the numbers live there. This module only carries them out:
--   * charge rises on a seam that breaks and on a creature driven off. Both are read from the world, so a
--     girl whose bond is at max still charges, and nothing is bought,
--   * a full charge on the party's active girl can fire once, then it cools down,
--   * the effect touches SEAMS only: their own attributes, never a part. No geometry is made or moved,
--   * a fire sends one message to the client, which plays the 3.5 s cinematic.
--
-- The three wired girls: Ines Marrow (Ember), Wrenna Pike (Tide), Sable Vane (Umbra). Their cards already
-- carry the family, so the ultimate needs no per-girl row: the family decides the effect.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Shared = ReplicatedStorage:WaitForChild("Shared")
local Ultimate = require(Shared:WaitForChild("Ultimate"))
local Roster = require(Shared:WaitForChild("Roster"))

local GirlUltimate = {}

GirlUltimate.REMOTE = "HG_Ultimate"
GirlUltimate.FIRE = "HG_UltimateFire"

local state = {} -- player -> { charge, readyAt, fired, family }

local function blank()
	return { charge = 0, readyAt = 0, fired = 0, family = "Ember" }
end

local function of(player: Player)
	local s = state[player]
	if not s then
		s = blank()
		state[player] = s
	end
	return s
end

local function girlById(id: string)
	for _, girl in ipairs(Roster.all) do
		if girl.id == id then
			return girl
		end
	end
	return nil
end

-- The active girl of the party: the ultimate is her family's.
local function activeGirl(player: Player)
	local id = player:GetAttribute("Cards_active") or "mica"
	return girlById(id), id
end

local function push(player: Player)
	local s = of(player)
	local girl, id = activeGirl(player)
	local family = (girl and girl.family) or "Ember"
	s.family = family
	player:SetAttribute("HG_UltCharge", s.charge)
	player:SetAttribute("HG_UltMax", Ultimate.CHARGE.cap)
	player:SetAttribute("HG_UltFamily", family)
	player:SetAttribute("HG_UltGirl", id)
	player:SetAttribute("HG_UltReadyAt", s.readyAt)
	player:SetAttribute("HG_UltFired", s.fired)
	player:SetAttribute("HG_UltLabel", Ultimate.label(s.charge, os.clock(), s.readyAt, family))
end

-- The seams this family may touch, nearest first, inside the family's radius.
local function seamsNear(position: Vector3, radius: number): { Model }
	local found = {}
	for _, thing in ipairs(workspace:GetDescendants()) do
		if thing:IsA("Model") and thing:GetAttribute("SeamTier") and not thing:GetAttribute("Spent") then
			local gap = (thing:GetPivot().Position - position).Magnitude
			if gap <= radius then
				table.insert(found, { seam = thing, gap = gap })
			end
		end
	end
	table.sort(found, function(a, b)
		return a.gap < b.gap
	end)
	local list = {}
	for index, row in ipairs(found) do
		if index > 8 then
			break
		end
		list[index] = row.seam
	end
	return list
end

local function letterUp(letter: string): string
	local letters = { "I", "II", "III", "IV", "V" }
	local at = 1
	for index, value in ipairs(letters) do
		if value == tostring(letter) then
			at = index
		end
	end
	return letters[math.min(at + Ultimate.REDEEM.grade, #letters)]
end

-- What the fired family does. Only seam attributes change; nothing is built, moved or destroyed.
function GirlUltimate.apply(player: Player, family: string, origin: Vector3): string
	local row = Ultimate.FAMILIES[family]
	if not row or row.wired ~= true then
		return "not wired"
	end
	local seams = seamsNear(origin, row.radius)
	if #seams == 0 then
		return "no seam in reach"
	end
	local touched = 0
	if row.kind == "swing" then
		for index = 1, math.min(row.seams, #seams) do
			local seam = seams[index]
			local needed = seam:GetAttribute("Hits") or 3
			seam:SetAttribute("MineStr", needed)
			seam:SetAttribute("HG_Ultimatum", os.clock())
			touched += 1
		end
	elseif row.kind == "grade" then
		local seam = seams[1]
		local shown = seam:GetAttribute("Grade")
		if type(shown) == "string" then
			seam:SetAttribute("Grade", letterUp(shown))
		elseif type(shown) == "number" then
			seam:SetAttribute("Grade", math.min(5, shown + Ultimate.REDEEM.grade))
		end
		seam:SetAttribute("HG_Ultimatum", os.clock())
		touched = 1
	elseif row.kind == "reveal" then
		local untilAt = os.clock() + Ultimate.REDEEM.reveal
		for _, seam in ipairs(seamsNear(origin, row.radius)) do
			seam:SetAttribute("HG_Revealed", untilAt)
			touched += 1
		end
		local seam = seams[1]
		local needed = seam:GetAttribute("Hits") or 3
		seam:SetAttribute("MineStr", needed)
		seam:SetAttribute("HG_Ultimatum", os.clock())
	end
	workspace:SetAttribute("HG_UltLast", string.format("%s: %s, %d seam(s)", family, row.name, touched))
	print(string.format("[Ultimate] %s fired %s (%s) on %d seam(s) near %s", player.Name, row.name, family,
		touched, tostring(origin)))
	return string.format("%d seam(s)", touched)
end

-- Charge from a cut, a fight or a core. The same sources that pay bond.
function GirlUltimate.award(player: Player, source: string)
	if not player or not player.Parent then
		return
	end
	local s = of(player)
	local before = s.charge
	s.charge = Ultimate.add(s.charge, source)
	if s.charge ~= before then
		push(player)
	end
end

function GirlUltimate.fire(player: Player): (boolean, string)
	local s = of(player)
	local girl = activeGirl(player)
	local family = s.family
	local ok, reason = Ultimate.canFire(s.charge, os.clock(), s.readyAt, family)
	if not ok then
		player:SetAttribute("HG_UltReason", reason)
		return false, reason
	end
	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	if not root then
		return false, "no character"
	end
	local outcome = GirlUltimate.apply(player, family, root.Position)
	s.charge = 0
	s.readyAt = os.clock() + Ultimate.COOLDOWN
	s.fired += 1
	push(player)
	player:SetAttribute("HG_UltOutcome", outcome)
	local remote = ReplicatedStorage:FindFirstChild(GirlUltimate.REMOTE)
	if remote and remote:IsA("RemoteEvent") then
		remote:FireClient(player, {
			family = family,
			girl = girl and girl.name or "her",
			name = Ultimate.FAMILIES[family] and Ultimate.FAMILIES[family].name or "Final",
			seconds = Ultimate.CINEMATIC,
			outcome = outcome,
		})
	end
	return true, outcome
end

function GirlUltimate.start()
	if GirlUltimate._started then
		return GirlUltimate
	end
	GirlUltimate._started = true
	local remote = ReplicatedStorage:FindFirstChild(GirlUltimate.REMOTE)
	if not remote then
		remote = Instance.new("RemoteEvent")
		remote.Name = GirlUltimate.REMOTE
		remote.Parent = ReplicatedStorage
	end
	local fire = ReplicatedStorage:FindFirstChild(GirlUltimate.FIRE)
	if not fire then
		fire = Instance.new("RemoteEvent")
		fire.Name = GirlUltimate.FIRE
		fire.Parent = ReplicatedStorage
	end
	fire.OnServerEvent:Connect(function(player)
		GirlUltimate.fire(player)
	end)
	-- What pays charge is an event in the world, not a bar that can fill up: a seam that BREAKS pays `cut`,
	-- and a creature that is DRIVEN OFF pays `fight`. Neither depends on bond, so a girl whose bond is at
	-- max still charges her final. One connection a model, and no polling.
	local watching = {}

	local function nearestPlayer(position: Vector3): Player?
		local best, gap = nil, 24
		for _, player in ipairs(Players:GetPlayers()) do
			local character = player.Character
			local root = character and character:FindFirstChild("HumanoidRootPart")
			if root then
				local distance = (root.Position - position).Magnitude
				if distance <= gap then
					best, gap = player, distance
				end
			end
		end
		return best
	end

	local function watch(model: Instance, attribute: string, source: string, isEvent: (any) -> boolean)
		if watching[model] then
			return
		end
		watching[model] = true
		model:GetAttributeChangedSignal(attribute):Connect(function()
			local value = model:GetAttribute(attribute)
			if not isEvent(value) then
				return
			end
			local who = nearestPlayer(model:GetPivot().Position)
			if who then
				GirlUltimate.award(who, source)
			end
		end)
	end

	local function watchWorld(thing: Instance)
		if not thing:IsA("Model") then
			return
		end
		if thing:GetAttribute("SeamTier") then
			watch(thing, "Spent", "cut", function(value)
				return value == true
			end)
		elseif thing:GetAttribute("HG_Fled") ~= nil then
			local seen = tonumber(thing:GetAttribute("HG_Fled")) or 0
			watch(thing, "HG_Fled", "fight", function(value)
				local now = tonumber(value) or 0
				local rose = now > seen
				seen = now
				return rose
			end)
		end
	end

	for _, thing in ipairs(workspace:GetDescendants()) do
		watchWorld(thing)
	end
	workspace.DescendantAdded:Connect(watchWorld)

	local function join(player)
		state[player] = blank()
		player:GetAttributeChangedSignal("Cards_active"):Connect(function()
			push(player)
		end)
		push(player)
	end
	for _, player in ipairs(Players:GetPlayers()) do
		join(player)
	end
	Players.PlayerAdded:Connect(join)
	Players.PlayerRemoving:Connect(function(player)
		state[player] = nil
	end)
	workspace:SetAttribute("HG_UltContract", string.format("cut %d, fight %d, cap %d, cooldown %d s, cinematic %.1f s",
		Ultimate.CHARGE.cut, Ultimate.CHARGE.fight, Ultimate.CHARGE.cap, Ultimate.COOLDOWN, Ultimate.CINEMATIC))
	print("[Ultimate] contract live: " .. tostring(workspace:GetAttribute("HG_UltContract")))
	return GirlUltimate
end

return GirlUltimate
