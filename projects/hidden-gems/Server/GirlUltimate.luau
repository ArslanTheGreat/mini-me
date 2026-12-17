--!nonstrict
-- ServerScriptService/BetaServer/GirlUltimate
-- Pass 148 plus item 10: the ultimate, wired end to end for four families: Ember, Tide, Umbra and Verdant.
--
-- The contract is `Shared/Ultimate`: all the numbers live there. This module only carries them out:
--   * charge rises on a seam that breaks and on a creature driven off. Both are read from the world, so a
--     girl whose bond is at max still charges, and nothing is bought,
--   * a full charge on the party's active girl can fire once, then it cools down,
--   * seam families touch seam attributes only; Verdant sets two timers on live critters and hits them with
--     MineLife.playerHit. No geometry is made or moved,
--   * a fire sends one message to the client, which plays the 3.5 s cinematic and Verdant roots.
--
-- The four wired families: Ember, Tide, Umbra and Verdant. Cards already carry the family, so the ultimate
-- needs no per-girl row: the family decides the effect.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Shared = ReplicatedStorage:WaitForChild("Shared")
local Ultimate = require(Shared:WaitForChild("Ultimate"))
local Roster = require(Shared:WaitForChild("Roster"))

local GirlUltimate = {}

GirlUltimate.REMOTE = "HG_Ultimate"
GirlUltimate.FIRE = "HG_UltimateFire"
GirlUltimate._started = false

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

local function forceSeamMineStr(seam, needed)
	-- Pass 19 round 8: a NaN, infinite or non-positive Hits attribute must not reach math.clamp.
	local n = tonumber(needed)
	if n == nil or n ~= n or n == math.huge or n == -math.huge or n < 1 then
		n = 3
	end
	needed = math.floor(n)
	-- Pass 8 round 18: forcing MineStr near the break must also update the visible stage.
	seam:SetAttribute("MineStr", needed)
	local stage = math.clamp(needed, 0, 3)
	seam:SetAttribute("Stage", stage)
	seam:SetAttribute("DamageStage", stage)
	seam:SetAttribute("StageName", if stage >= 3 then "BROKEN" elseif stage == 2 then "CHIPPED" elseif stage == 1 then "CRACKED" else "INTACT")
end

local ROOT_KINDS = { beetle = true, moth = true, crab = true, bat = true }

local function mineLife()
	local ok, mod = pcall(function()
		return require(script.Parent:WaitForChild("MineLife"))
	end)
	return if ok then mod else nil
end

-- Live critters in reach: flat distance and within the vertical band, nearest first, worms excluded.
local function crittersNear(position: Vector3, radius: number, vertical: number, limit: number): { Model }
	local found = {}
	for _, thing in ipairs(workspace:GetDescendants()) do
		if thing:IsA("Model") then
			local kind = thing:GetAttribute("Kind")
			local hp = tonumber(thing:GetAttribute("HP")) or 0
			if ROOT_KINDS[kind] and hp > 0 then
				local at = thing:GetPivot().Position
				local dx = at.X - position.X
				local dz = at.Z - position.Z
				local flat = math.sqrt(dx * dx + dz * dz)
				if flat <= radius and math.abs(at.Y - position.Y) <= vertical then
					table.insert(found, { model = thing, gap = flat })
				end
			end
		end
	end
	table.sort(found, function(a, b)
		return a.gap < b.gap
	end)
	local list = {}
	for index, entry in ipairs(found) do
		if index > limit then
			break
		end
		list[index] = entry.model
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

-- What the fired family does. Seam families change seam attributes; Verdant roots lock live critters with
-- two time attributes and MineLife.playerHit. No geometry is made here.
function GirlUltimate.apply(player: Player, family: string, origin: Vector3): (string, { Vector3 }?)
	local row = Ultimate.FAMILIES[family]
	if not row or row.wired ~= true then
		return "not wired"
	end
	if row.kind == "roots" then
		local targets = crittersNear(origin, row.radius or 18, 6, row.targets or 3)
		if #targets == 0 then
			return "no creature in reach"
		end
		local now = os.clock()
		local hold = row.hold or 3.0
		local slowSeconds = row.slowSeconds or 2.0
		local duration = row.duration or (hold + slowSeconds)
		local rootUntil = now + hold
		local slowUntil = now + duration
		local positions = {}
		local MineLife = mineLife()
		for _, model in ipairs(targets) do
			model:SetAttribute("HG_RootUntil", rootUntil)
			model:SetAttribute("HG_RootSlowUntil", slowUntil)
			table.insert(positions, model:GetPivot().Position)
			local function tick()
				if not model.Parent then
					return
				end
				local hp = tonumber(model:GetAttribute("HP")) or 0
				if hp <= 0 then
					return
				end
				if MineLife and type(MineLife.playerHit) == "function" then
					pcall(function()
						MineLife.playerHit(player, model, 15)
					end)
				end
			end
			tick()
			for step = 1, (row.ticks or 3) - 1 do
				task.delay(step * 1.0, tick)
			end
		end
		local slowPct = math.floor((row.slow or 0.4) * 100 + 0.5)
		local outcome = string.format("%d rooted", #targets)
		workspace:SetAttribute("HG_UltLast", string.format("%s: %s, %d rooted", family, row.name, #targets))
		print(string.format("[Ultimate] %s fired %s (%s): targets %d, rooted %d, reach %d, hold %.1f s, damage %dx%d = %d, slow %d%% for %.1f s, duration %.1f s",
			player.Name, row.name, family, #targets, #targets, row.radius or 18, hold, 15, row.ticks or 3, 15 * (row.ticks or 3),
			slowPct, slowSeconds, duration))
		return outcome, positions
	end
	if row.kind == "wind" or row.kind == "gale" then
		-- Gale - Long Wind: 6.0 s of full sprint wind and one extra air jump. Walk 18 and sprint 26 are untouched.
		local now = os.clock()
		local duration = row.duration or row.seconds or 6.0
		local jumps = row.jumps or row.jump or 1
		local untilAt = now + duration
		player:SetAttribute("HG_GaleUntil", untilAt)
		player:SetAttribute("HG_GaleJumps", jumps)
		player:SetAttribute("HG_GaleWind", true)
		player:SetAttribute("HG_GaleJumpUsed", false)
		local character = player.Character
		if character then
			character:SetAttribute("HG_GaleUntil", untilAt)
		end
		task.delay(duration, function()
			if (tonumber(player:GetAttribute("HG_GaleUntil")) or 0) <= os.clock() then
				player:SetAttribute("HG_GaleWind", false)
			end
		end)
		local outcome = string.format("wind %.1f s", duration)
		workspace:SetAttribute("HG_UltLast", string.format("%s: %s, %s", family, row.name, outcome))
		print(string.format("[Ultimate] %s fired %s (%s): wind %.1f s, air jumps %d, walk 18, sprint 26",
			player.Name, row.name, family, duration, jumps))
		return outcome
	end
	if row.kind == "dawn" or row.kind == "radiant" then
		-- Radiant - Dawn Hold: 8.0 s warm ring, next core cut pays one grade higher, next fall is caught once.
		local now = os.clock()
		local duration = row.duration or row.seconds or 8.0
		local bonus = row.grade or 1
		local catches = row.catches or row.catch or 1
		local untilAt = now + duration
		player:SetAttribute("HG_DawnUntil", untilAt)
		player:SetAttribute("HG_DawnCutReady", true)
		player:SetAttribute("HG_DawnFallReady", true)
		player:SetAttribute("HG_DawnGrade", bonus)
		player:SetAttribute("HG_DawnCatches", catches)
		player:SetAttribute("HG_DawnRing", true)
		local character = player.Character
		if character then
			character:SetAttribute("HG_DawnUntil", untilAt)
		end
		task.delay(duration, function()
			if (tonumber(player:GetAttribute("HG_DawnUntil")) or 0) <= os.clock() then
				player:SetAttribute("HG_DawnRing", false)
				player:SetAttribute("HG_DawnCutReady", false)
				player:SetAttribute("HG_DawnFallReady", false)
			end
		end)
		local outcome = string.format("dawn %.1f s", duration)
		workspace:SetAttribute("HG_UltLast", string.format("%s: %s, %s", family, row.name, outcome))
		print(string.format("[Ultimate] %s fired %s (%s): warm ring %.1f s, next core cut +%d grade, next fall caught %d",
			player.Name, row.name, family, duration, bonus, catches))
		return outcome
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
			forceSeamMineStr(seam, needed)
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
		forceSeamMineStr(seam, needed)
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
		player:SetAttribute("HG_UltReason", "no character")
		return false, "no character"
	end
	local outcome, roots = GirlUltimate.apply(player, family, root.Position)
	player:SetAttribute("HG_UltReason", nil)
	s.charge = 0
	s.readyAt = os.clock() + Ultimate.COOLDOWN
	s.fired += 1
	push(player)
	player:SetAttribute("HG_UltOutcome", outcome)
	local remote = ReplicatedStorage:FindFirstChild(GirlUltimate.REMOTE)
	if remote and remote:IsA("RemoteEvent") then
		local payload = {
			family = family,
			girl = girl and girl.name or "her",
			name = Ultimate.FAMILIES[family] and Ultimate.FAMILIES[family].name or "Final",
			seconds = Ultimate.CINEMATIC,
			outcome = outcome,
		}
		local row = Ultimate.FAMILIES[family]
		if row and row.kind == "roots" then
			payload.roots = roots or {}
		end
		remote:FireClient(player, payload)
	end
	return true, outcome
end

function GirlUltimate.start()
	if GirlUltimate._started then
		return GirlUltimate
	end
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
		model.AncestryChanged:Connect(function(_, parent)
			if not parent then
				watching[model] = nil
			end
		end)
		model:GetAttributeChangedSignal(attribute):Connect(function()
			local value = model:GetAttribute(attribute)
			if not isEvent(value) then
				return
			end
							local who = nearestPlayer((model :: Model):GetPivot().Position)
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
			local initial = tonumber(thing:GetAttribute("HG_Fled"))
			if initial == nil or initial ~= initial or initial == math.huge or initial == -math.huge then
				initial = 0
			end
			local seen = initial
			watch(thing, "HG_Fled", "fight", function(value)
				local now = tonumber(value)
				if now == nil or now ~= now or now == math.huge or now == -math.huge then
					return false
				end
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
	GirlUltimate._started = true
	return GirlUltimate
end

return GirlUltimate
