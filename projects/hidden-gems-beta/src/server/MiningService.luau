-- The mining loop. Hit-based, per player, server owned.

local Players = game:GetService('Players')
local Shared = game:GetService('ReplicatedStorage').Shared
local Config = require(Shared.Config)
local Mining = require(Shared.Mining)
local Save = require(script.Parent.Save)
local Nodes = require(script.Parent.Nodes)

local MiningService = {}

local state = {}
local holder = nil

local function nodeState(model)
	local s = state[model]
	if not s then
		s = { hits = {}, respawnAt = 0 }
		state[model] = s
	end
	return s
end

local function coin()
	return math.random()
end

local function reward(player, model)
	local profile = Save.profile(player)
	local kind = model:GetAttribute('Kind') or 'tier1'
	local core = Mining.makeCore(kind, coin(), coin())
	-- Pass 81: a profile with no cores table made this line throw, so a physical break paid no core.
	profile.cores = profile.cores or {}
	table.insert(profile.cores, core)
	Save.push(player)
	Save.toast(player, 'Found a ' .. core.label)
	-- Save the moment the core is cut, not when the player leaves. A phone player who
	-- closes the app right here keeps the core.
	local saved = Save.save(player)
	print(string.format("[Save] core cut for %s, saved now=%s %s", player.Name, tostring(saved), Save.summary(player)))
end

local function setSpent(model, spent)
	model:SetAttribute('Spent', spent)
	for _, part in ipairs(model:GetDescendants()) do
		if part:IsA('BasePart') then
			part.Transparency = if spent then 0.8 else 0.25
			part.CanCollide = not spent
		end
	end
	local prompt = model:FindFirstChildWhichIsA('ProximityPrompt')
	if prompt then
		prompt.Enabled = not spent
		prompt.ActionText = if spent then 'Spent' else 'Mine'
	end
end

local function onPrompt(player, model)
	local s = nodeState(model)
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
	reward(player, model)
	s.respawnAt = os.clock() + (model:GetAttribute('Regrow') or 45)
	setSpent(model, true)
end

function MiningService.start()
	local count = Nodes.build()
	holder = workspace:FindFirstChild('BETA_Nodes')
	if holder then
		for _, model in ipairs(holder:GetChildren()) do
			local prompt = model:FindFirstChildWhichIsA('ProximityPrompt')
			if prompt then
				prompt.Triggered:Connect(function(player)
					onPrompt(player, model)
				end)
			end
		end
	end
	print('[BETA] mining ready, nodes = ' .. tostring(count))
end

function MiningService.regrow()
	if not holder then return end
	local now = os.clock()
	for _, model in ipairs(holder:GetChildren()) do
		local s = nodeState(model)
		if s.respawnAt > 0 and now >= s.respawnAt then
			s.respawnAt = 0
			s.hits = {}
			setSpent(model, false)
		end
	end
end
-- Test hook: lets a Studio session fire one hit without a real prompt press.
function MiningService._hit(player, model)
	onPrompt(player, model)
end

return MiningService