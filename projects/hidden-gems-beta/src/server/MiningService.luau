-- The mining loop. Hit-based, per player, server owned.

local Shared = game:GetService('ReplicatedStorage').Shared
local Config = require(Shared.Config)
local Mining = require(Shared.Mining)
local Save = require(script.Parent.Save)
local Nodes = require(script.Parent.Nodes)

local MiningService = {}

-- Pass 5 round 2: one bag cap and one refusal answer for every pickup, reward and restore path.
MiningService.CAPACITY = 24

-- Pass 88: one owner for cores, and it is the miner. Every module asks this list, so the bench cannot be
-- out of step with the pick. The list is the same table the profile saves.
_G.HG_CORES = _G.HG_CORES or {}

local function profile(player)
	return Save.profile(player)
end

function MiningService.cores(player)
	local list = _G.HG_CORES[player.UserId]
	if not list then
		list = profile(player).cores or {}
		profile(player).cores = list
		_G.HG_CORES[player.UserId] = list
	end
	-- Pass 89: a save round trip turns array keys into strings, and then #list is 0 while the table still
	-- holds two cores: that is why the bench saw no cores in the same table the miner wrote. Normalise it.
	local count = 0
	for _ in pairs(list) do
		count += 1
	end
	if count ~= #list then
		local arr = {}
		for _, v in pairs(list) do
			table.insert(arr, v)
		end
		table.sort(arr, function(a, b)
			return tostring(a) < tostring(b)
		end)
		_G.HG_CORES[player.UserId] = arr
		profile(player).cores = arr
		print(string.format("[Cores] normalised %d cores to an array for %s", #arr, player.Name))
		list = arr
	end
	return list
end

function MiningService.isFull(player)
	return #MiningService.cores(player) >= MiningService.CAPACITY
end

function MiningService.addCores(player, core)
	local list = MiningService.cores(player)
	if #list >= MiningService.CAPACITY then
		return nil, "full"
	end
	table.insert(list, core)
	profile(player).cores = list
	Save.push(player)
	Save.save(player)
	return #list
end

function MiningService.takeCores(player, n)
	local list = MiningService.cores(player)
	local want = math.max(1, math.floor(n or 1))
	local taken = {}
	for _ = 1, want do
		local core = table.remove(list)
		if core then
			table.insert(taken, core)
		end
	end
	profile(player).cores = list
	Save.push(player)
	Save.save(player)
	if want == 1 then
		return taken[1]
	end
	return taken
end

local state = {}
local holder = nil

local function nodeState(model)
	local s = state[model]
	if not s then
		-- lastHit is the ORE-DROPS rhythm: one hit a player every 0.4 s on this seam
		s = { hits = {}, respawnAt = 0, lastHit = {}, look = nil }
		state[model] = s
	end
	if not s.lastHit then
		s.lastHit = {}
	end
	return s
end

-- Remember the fresh look of every part once, before the first hit hides a shard or breaks the face. A
-- regrow puts those exact values back, so a starter rock stays solid and a mine seam keeps its own
-- pale face, glow and shards instead of turning into one uniform ghost.
local function rememberLook(model, s)
	if s.look then
		return
	end
	s.look = {}
	for _, part in ipairs(model:GetDescendants()) do
		if part:IsA('BasePart') and not (part.Parent and part.Parent.Name == 'Cracks') then
			s.look[part] = {
				Transparency = part.Transparency,
				CanCollide = part.CanCollide,
				Color = part.Color,
			}
		end
	end
end

local function coin()
	return math.random()
end

local function reward(player, model, quiet)
	Save.profile(player)
	-- PhysicalMining owns the loose core and its Take prompt; its hit call must not also add a core to the bag.
	if quiet then
		return
	end
	local kind = model:GetAttribute('Kind') or 'tier1'
	local core = Mining.makeCore(kind, coin(), coin())
	-- Pass 88: the miner owns the list, so the payout and the bench always agree.
	local held = MiningService.addCores(player, core)
	if not held then
		Save.toast(player, 'Bag is full')
		return
	end
	Save.push(player)
	Save.toast(player, 'Found a ' .. core.label)
	-- Save the moment the core is cut, not when the player leaves. A phone player who
	-- closes the app right here keeps the core.
	local saved = Save.save(player)
	print(string.format("[Save] core cut for %s, saved now=%s %s", player.Name, tostring(saved), Save.summary(player)))
end

local function setSpent(model, spent)
	local s = nodeState(model)
	rememberLook(model, s)
	model:SetAttribute('Spent', spent)
	for _, part in ipairs(model:GetDescendants()) do
		if part:IsA('BasePart') and not (part.Parent and part.Parent.Name == 'Cracks') then
			if spent then
				part.Transparency = 0.8
				part.CanCollide = false
			else
				local fresh = s.look[part]
				if fresh then
					part.Transparency = fresh.Transparency
					part.CanCollide = fresh.CanCollide
					part.Color = fresh.Color
				else
					part.Transparency = 0.25
					part.CanCollide = true
				end
			end
		end
	end
	local prompt = model:FindFirstChildWhichIsA('ProximityPrompt')
	if prompt then
		prompt.Enabled = not spent
		prompt.ActionText = if spent then 'Spent' else 'Mine'
	end
end

local function onPrompt(player, model, quiet)
	local s = nodeState(model)
	rememberLook(model, s)
	if s.respawnAt > os.clock() then
		Save.toast(player, 'This seam is spent. It regrows soon.')
		return
	end
	local profile = Save.profile(player)
	local need = model:GetAttribute('Pick') or 1
	if (profile.pick or 1) < need then
		Save.toast(player, 'This seam needs a ' .. (Config.picks[need] or 'better pick') .. '.')
		return
	end
	-- ORE-DROPS.md: a hit every 0.4 s. A faster trigger is dropped, not queued, so three hits always
	-- take three swings of the pickaxe and the third reads as the break.
	local now = os.clock()
	local last = s.lastHit[player.UserId] or -math.huge
	if now - last < (Config.hitInterval or 0.4) then
		return
	end
	s.lastHit[player.UserId] = now
	local hits = (s.hits[player.UserId] or 0) + 1
	s.hits[player.UserId] = hits
	local needed = model:GetAttribute('Hits') or 2
	if hits < needed then
		local prompt = model:FindFirstChildWhichIsA('ProximityPrompt')
		if prompt then prompt.ActionText = 'Mine (' .. (needed - hits) .. ')' end
		return
	end
	s.hits[player.UserId] = 0
	local prompt = model:FindFirstChildWhichIsA('ProximityPrompt')
	if prompt then prompt.ActionText = 'Mine' end
	reward(player, model, quiet)
	s.respawnAt = os.clock() + (model:GetAttribute('Regrow') or 45)
	setSpent(model, true)
end

local started = false

function MiningService.start()
	if started then return end
	started = true
	-- Nodes adopts the folder the mine already fills; it returns the children first, the count second.
	local _, count = Nodes.build()
	holder = workspace:FindFirstChild('BETA_Nodes')
	if holder then
		for _, model in ipairs(holder:GetChildren()) do
			local prompt = model:FindFirstChildWhichIsA('ProximityPrompt')
			if prompt and not prompt:GetAttribute('HG_MinePrompt') then
				prompt:SetAttribute('HG_MinePrompt', true)
				prompt.Triggered:Connect(function(player)
					onPrompt(player, model)
				end)
			end
		end
	end
	task.spawn(function()
		while true do
			task.wait(1)
			MiningService.regrow()
		end
	end)
	print('[BETA] mining ready and regrowing, nodes = ' .. tostring(count))
end

function MiningService.regrow()
	if not holder or not holder.Parent then
		holder = workspace:FindFirstChild('BETA_Nodes')
	end
	if not holder then return end
	local now = os.clock()
	for _, model in ipairs(holder:GetChildren()) do
		local s = nodeState(model)
		if s.respawnAt > 0 and now >= s.respawnAt then
			s.respawnAt = 0
			s.hits = {}
			-- Back to a fresh seam: the strike counter, the stage, the break face and the paid flag all reset,
			-- so the next break takes the full hits again and pays its Shards and guide count again.
			model:SetAttribute('MineStr', 0)
			model:SetAttribute('Stage', 0)
			model:SetAttribute('StageName', 'INTACT')
			model:SetAttribute('PaidDust', nil)
			local cracks = model:FindFirstChild('Cracks')
			if cracks then
				cracks:Destroy()
			end
			setSpent(model, false)
		end
	end
end
-- Called by the physical strike before the first chip hides a shard, so the fresh look is captured.
function MiningService.remember(model)
	local s = nodeState(model)
	rememberLook(model, s)
end

-- Test hook: lets a Studio session fire one hit without a real prompt press.
function MiningService._hit(player, model, quiet)
	onPrompt(player, model, quiet)
end

return MiningService