-- The mining loop. Hit-based, per player, server owned.

local Shared = game:GetService('ReplicatedStorage'):WaitForChild("Shared")
local Config = require(Shared.Config)
local Mining = require(Shared.Mining)
local Save = require((script.Parent :: any).Save)
local Nodes = require((script.Parent :: any).Nodes)

local MiningService = {}

-- Pass 5 round 2: one bag cap and one refusal answer for every pickup, reward and restore path.
MiningService.CAPACITY = 24

-- Same stage names PhysicalMining publishes, so prompt and physical hits show the same face.
local STAGES = { "INTACT", "CRACKED", "CHIPPED", "BROKEN" }

-- Pass 88: one owner for cores, and it is the miner. Every module asks this list, so the bench cannot be
-- out of step with the pick. The list is the same table the profile saves.
_G.HG_CORES = _G.HG_CORES or {}

local function profile(player)
	return Save.profile(player)
end

function MiningService.cores(player)
	-- Pass 28 round 18: a non-Instance player must not be read for UserId.
	if typeof(player) ~= "Instance" then
		return {}
	end
	-- Pass 25 round 17: a non-table HG_CORES container must be replaced before it is indexed.
	if type(_G.HG_CORES) ~= "table" then
		_G.HG_CORES = {}
	end
	local list = _G.HG_CORES[player.UserId]
	-- Pass 22 round 9: a non-table saved cores value must not reach pairs or the bag.
	if list ~= nil and type(list) ~= "table" then
		list = nil
	end
	if not list then
		list = profile(player).cores
		if type(list) ~= "table" then
			list = {}
		end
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
	-- Pass 43 round 8: a non-Instance player must not reach profile or Save.
	if typeof(player) ~= "Instance" then
		return nil, "bad player"
	end
	-- Pass 9 round 16: only a real core table may enter the bag; nil must not report "full" or save.
	if type(core) ~= "table" or type(core.label) ~= "string" then
		return nil, "bad core"
	end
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
	-- Pass 43 round 9: a non-Instance player must not reach profile or Save.
	if typeof(player) ~= "Instance" then
		return nil
	end
	local list = MiningService.cores(player)
	-- Pass 29 round 18: a non-number, non-string count must not be passed to tonumber.
	if type(n) ~= "number" and type(n) ~= "string" then
		n = 1
	end
	-- Pass 9 round 17: NaN, fractional or non-positive take counts must become one whole core, not an error.
	local raw = tonumber(n) or 1
	if not (raw >= 1) then
		raw = 1
	end
	local want = math.max(1, math.floor(raw))
	-- Pass 10 round 17: cap the loop to the cores present so an infinite count cannot hang.
	local take = math.min(want, #list)
	local taken = {}
	for _ = 1, take do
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
	-- Pass 44 round 15: a truthy non-table state entry must be replaced before indexing.
	if type(s) ~= "table" then
		s = nil
	end
	if not s then
		-- lastHit is the ORE-DROPS rhythm: one hit a player every 0.4 s on this seam
		s = { hits = {}, respawnAt = 0, lastHit = {}, look = nil }
		state[model] = s
	end
	-- Pass 44 round 16: a truthy non-table lastHit map must be replaced before indexing.
	if type(s.lastHit) ~= "table" then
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

-- Play walk-around fix: a seam shows its grade on the wall, so the prompt-path core must carry
-- that grade and the break must pay the seam's tier Shards, the same as PhysicalMining's path.
local function seamGradeNumber(model): number?
	local names = if type(Config) == 'table' and type(Config.gradeNames) == 'table' and #Config.gradeNames > 0 then Config.gradeNames else { 'I', 'II', 'III', 'IV', 'V' }
	local function whole(value): number?
		if type(value) == 'number' and value == value and math.abs(value) ~= math.huge and value >= 1 then
			return math.clamp(math.floor(value), 1, #names)
		end
		return nil
	end
	local shown = model:GetAttribute('Grade')
	local number = whole(shown)
	if number then
		return number
	end
	if type(shown) == 'string' and shown ~= '' then
		for index, name in ipairs(names) do
			if name == shown then
				return index
			end
		end
		number = whole(tonumber(shown))
		if number then
			return number
		end
	end
	return whole(model:GetAttribute('GradeNumber'))
end

local function seamShardAmount(model): number
	local tier = model:GetAttribute('SeamTier')
	if type(tier) ~= 'string' or tier == '' then
		tier = 'timber'
	end
	local economy = if type(Config) == 'table' and type(Config.economy) == 'table' then Config.economy else {}
	local byTier = if type(economy.shardsPerTier) == 'table' then economy.shardsPerTier else {}
	local amount = tonumber(byTier[tier]) or tonumber(economy.shardsPerSeam) or 5
	if amount ~= amount or math.abs(amount) == math.huge or amount <= 0 then
		amount = 5
	end
	return math.max(1, math.floor(amount + 0.5))
end

local function reward(player, model, quiet)
	Save.profile(player)
	-- PhysicalMining owns the loose core and its Take prompt; its hit call must not also add a core to the bag.
	if quiet then
		return
	end
	-- Pass 11 round 15: a rush seam pays through SeamRush.paid (triple Shards and a heavy
	-- core); the normal core reward here would add a second core to the bag.
	if model:GetAttribute('Rush') then
		return
	end
	-- Pass 44 round 18: a non-string Kind attribute must not reach Mining.makeCore.
	local kind = model:GetAttribute('Kind')
	if type(kind) ~= 'string' or kind == '' then
		kind = 'tier1'
	end
	local core = Mining.makeCore(kind, coin(), coin())
	local forced = seamGradeNumber(model)
	if type(core) == 'table' and forced then
		core.grade = forced
		core.gradeName = Config.gradeNames[forced]
		core.label = 'Tier ' .. tostring(core.tier) .. ' core (' .. tostring(core.gradeName) .. ')'
	end
	-- Pass 88: the miner owns the list, so the payout and the bench always agree.
	local held = MiningService.addCores(player, core)
	if not held then
		Save.toast(player, 'Bag is full')
	else
		Save.push(player)
		Save.toast(player, 'Found a ' .. core.label)
	end
	-- Play walk-around fix: the prompt path paid no Shards at all, so BETA_Shards stayed 0 after
	-- PaidDust=true. Pay the seam tier's Shards and advance the quest count like the strike path.
	local tier = model:GetAttribute('SeamTier')
	if type(tier) ~= 'string' or tier == '' then
		tier = 'timber'
	end
	pcall(function()
		local DeepWell = require(script.Parent:WaitForChild('DeepWell'))
		if type(DeepWell) == 'table' and type(DeepWell.addDust) == 'function' then
			local amount = seamShardAmount(model)
			local total = DeepWell.addDust(player, amount)
			print(string.format("[Shards] seam %s paid %d, Shards now %s", tostring(model.Name), amount, tostring(total)))
		end
	end)
	pcall(function()
		local Guidance = require(script.Parent:WaitForChild('Guidance'))
		if type(Guidance) == 'table' and type(Guidance.seamBroke) == 'function' then
			Guidance.seamBroke(player, tier)
		end
	end)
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
	local prompt = model:FindFirstChildWhichIsA('ProximityPrompt', true)
	if prompt then
		prompt.Enabled = not spent
		prompt.ActionText = if spent then 'Spent' else 'Mine'
	end
end

local function onPrompt(player, model, quiet)
	-- Pass 43 round 11: a non-Instance player must not reach Save.profile or toast.
	if typeof(player) ~= "Instance" then
		return
	end
	-- Pass 43 round 12: a non-Instance model must not be read or stamped.
	if typeof(model) ~= "Instance" then
		return
	end
	local s = nodeState(model)
	rememberLook(model, s)
	if s.respawnAt > os.clock() then
		Save.toast(player, 'This seam is spent. It regrows soon.')
		return
	end
	local profile = Save.profile(player)
	-- Pass 337: normalize the requirement the same way PhysicalMining.strike does, so a
	-- fractional, string, zero or NaN Pick attribute names the same pick on both prompt paths.
	-- The gate rule is unchanged: it still compares saved profile.pick with the requirement.
	local need = tonumber(model:GetAttribute('Pick')) or 1
	if not (need >= 1) then
		need = 1
	end
	-- Pass 21 round 20: an infinite Pick requirement on the prompt path must fall back to 1.
	if need == math.huge then
		need = 1
	end
	need = math.max(1, math.floor(need))
	-- Pickaxe progression: a deeper seam tier and a higher grade raise the pick it needs, the same
	-- floor as PhysicalMining.strike: Dark needs Stone, Vault needs Copper, and grades III/IV/V need
	-- Copper/Iron/Gold through Config.economy.pickByGrade.
	local seamTierId = model:GetAttribute('SeamTier')
	if type(seamTierId) == 'string' then
		local tierNeed = if seamTierId == 'vault' then 3 elseif seamTierId == 'dark' then 2 else 1
		need = math.max(need, tierNeed)
	end
	local rawGrade = model:GetAttribute('GradeNumber')
	if rawGrade == nil then
		rawGrade = model:GetAttribute('Grade')
	end
	local seamGradeNo = tonumber(rawGrade)
	local gradePicks = if type(Config) == 'table' and type(Config.economy) == 'table' then Config.economy.pickByGrade else nil
	if seamGradeNo and seamGradeNo == seamGradeNo and math.abs(seamGradeNo) ~= math.huge and type(gradePicks) == 'table' and #gradePicks > 0 then
		local g = math.clamp(math.floor(seamGradeNo), 1, #gradePicks)
		local gradeNeed = tonumber(gradePicks[g])
		if gradeNeed and gradeNeed == gradeNeed and gradeNeed >= 1 and gradeNeed ~= math.huge then
			need = math.max(need, math.floor(gradeNeed))
		end
	end
	-- Pass 9 round 15: NaN, fractional or string profile pick values must not skip or error the tier gate.
	local pick = tonumber(profile.pick) or 1
	if not (pick >= 1) then
		pick = 1
	end
	-- Pass 23 round 10: an infinite saved pick must not pass the tier gate.
	if pick == math.huge then
		pick = 1
	end
	pick = math.floor(pick)
	-- Keep the pass 337 gate line pin while comparing the sanitized saved pick; the real profile table is not mutated.
	profile = { pick = pick }
	if (profile.pick or 1) < need then
		-- Pass 336: same article rule as PhysicalMining.strike (Iron and Obsidian take "an").
		-- Pass 44 round 17: a non-table Config.picks must not be indexed.
		local picks = Config.picks
		if type(picks) ~= 'table' then
			picks = {}
		end
		local picked = picks[need]
		local article = if picked and (string.sub(picked, 1, 1) == 'I' or string.sub(picked, 1, 1) == 'O') then 'an' else 'a'
		Save.toast(player, 'This seam needs ' .. article .. ' ' .. (picked or 'better pick') .. '.')
		return
	end
	-- ORE-DROPS.md: a hit every 0.4 s. A faster prompt trigger is dropped, not queued. PhysicalMining
	-- already checked its own swing interval, so a quiet hit is never dropped a second time.
	local now = os.clock()
	if not quiet then
		local last = s.lastHit[player.UserId] or -math.huge
		-- Pass 20 round 16: a non-number, NaN or non-positive hitInterval must fall back to 0.4 s.
		local hitInterval = tonumber(Config.hitInterval) or 0.4
		if hitInterval ~= hitInterval or hitInterval <= 0 or math.abs(hitInterval) == math.huge then
			hitInterval = 0.4
		end
		if now - last < hitInterval then
			return
		end
	end
	s.lastHit[player.UserId] = now
	-- Pass 6 round 19: the default Hits count must match PhysicalMining's 4-hit default.
	local needed = model:GetAttribute('Hits') or 4
	if type(needed) ~= 'number' or not (needed >= 1) then
		needed = 4
	end
	-- Pass 21 round 18: an infinite Hits count on the prompt path must fall back to 4.
	if needed == math.huge then
		needed = 4
	end
	-- Pass 8 round 16: a fractional or NaN Hits/MineStr must not poison the shared hit count.
	needed = math.max(1, math.floor(needed))
	local shared = tonumber(model:GetAttribute('MineStr'))
	if not shared or not (shared >= 0) then
		shared = 0
	end
	-- Pass 21 round 19: an infinite MineStr count on the prompt path must fall back to 0.
	if shared == math.huge then
		shared = 0
	end
	shared = math.floor(shared)
	model:SetAttribute('MineStr', shared)
	local hits
	if quiet then
		-- Pass 5 round 7: PhysicalMining owns the shared hit count and writes MineStr before this call,
		-- so two players on one seam add to the same count and the seam always breaks and regrows.
		hits = tonumber(model:GetAttribute('MineStr')) or 0
	else
		-- Pass 5 round 7 and 9: prompt-driven hits use the seam's shared count too, and publish the same
		-- MineStr, Stage, StageName and PaidDust fields the physical path and the clients read.
		hits = math.min((tonumber(model:GetAttribute('MineStr')) or 0) + 1, needed)
		model:SetAttribute('MineStr', hits)
		-- Pass 8 round 16: the prompt path has no power blow, and its crack progress needs DamageStage.
		model:SetAttribute('LastHitPoints', 1)
		local stage = math.clamp(hits, 0, 3)
		model:SetAttribute('Stage', stage)
		model:SetAttribute('DamageStage', stage)
		model:SetAttribute('StageName', STAGES[stage + 1])
	end
	local prompt = model:FindFirstChildWhichIsA('ProximityPrompt', true)
	if hits < needed then
		if not quiet and prompt then
			prompt.ActionText = 'Mine (' .. (needed - hits) .. ')'
		end
		return
	end
	s.hits = {}
	if prompt then prompt.ActionText = 'Mine' end
	reward(player, model, quiet)
	if not quiet then
		-- PhysicalMining sets PaidDust itself after its own break payout; never before, or it would skip pay.
		model:SetAttribute('PaidDust', true)
	end
	-- Pass 19 round 20: a corrupted Regrow attribute must fall back to 45 seconds.
	local regrow = tonumber(model:GetAttribute('Regrow')) or 45
	if regrow ~= regrow or regrow <= 0 or math.abs(regrow) == math.huge then
		regrow = 45
	end
	s.respawnAt = os.clock() + regrow
	setSpent(model, true)
end

local function seamModels()
	local seen, out = {}, {}
	local okSeams, Seams = pcall(function()
		return require(Shared.Seams)
	end)
	if okSeams and Seams and type(Seams.all) == 'function' then
		local ok, entries = pcall(Seams.all)
		if ok and type(entries) == 'table' then
			for _, entry in ipairs(entries) do
				-- Pass 25 round 18: a non-table seam entry must not error its model read.
				local model = if type(entry) == "table" then entry.model else nil
				if model and not seen[model] then
					seen[model] = true
					table.insert(out, model)
				end
			end
		end
	end
	if holder and holder.Parent then
		for _, model in ipairs(holder:GetChildren()) do
			if not seen[model] then
				seen[model] = true
				table.insert(out, model)
			end
		end
	end
	return out
end

local started = false

function MiningService.start()
	if started then return end
	-- Pass 12 round 15: set the guard only after the build and wiring succeed, so a failed first
	-- start can retry instead of locking the module with no seams wired.
	-- Nodes adopts the folder the mine already fills; it returns the children first, the count second.
	local _, count = Nodes.build()
	holder = workspace:FindFirstChild('BETA_Nodes')
	-- Pass 6 round 2: wire every seam model from Seams.all plus the BETA_Nodes fallback, not only direct
	-- BETA_Nodes children. The HG_MinePrompt attribute is the duplicate guard.
	local wired = 0
	for _, model in ipairs(seamModels()) do
		local prompt = model:FindFirstChildWhichIsA('ProximityPrompt', true)
		-- Pass 7 round 8: a seam model with no prompt child gets one created on its first BasePart,
		-- then wired once by the same HG_MinePrompt guard.
		if not prompt then
			local host = model:FindFirstChildWhichIsA('BasePart', true) or model
			prompt = Instance.new('ProximityPrompt')
			prompt.Name = 'MinePrompt'
			prompt.ActionText = 'Mine'
			prompt.ObjectText = 'Seam'
			prompt.HoldDuration = 0
			prompt.MaxActivationDistance = 10
			prompt.RequiresLineOfSight = false
			prompt.Parent = host
		end
		if prompt and not prompt:GetAttribute('HG_MinePrompt') then
			prompt:SetAttribute('HG_MinePrompt', true)
			prompt.Triggered:Connect(function(player)
				onPrompt(player, model)
			end)
			wired += 1
		end
	end
	task.spawn(function()
		while true do
			task.wait(1)
			-- Pass 12 round 16: one bad seam must not stop the other seams from regrowing.
			pcall(MiningService.regrow)
		end
	end)
	started = true
	print('[BETA] mining ready and regrowing, nodes = ' .. tostring(count) .. ', prompts = ' .. tostring(wired))
end

-- Pass 5 round 6: every seam in the place can break and regrow, not only direct children of
-- workspace.BETA_Nodes. The old loop skipped the mine's VillageCavern/Tier_* outcrops and W02/W03
-- map folders, so a seam outside BETA_Nodes stayed spent forever.
function MiningService.regrow()
	if not holder or not holder.Parent then
		holder = workspace:FindFirstChild('BETA_Nodes')
	end
	local now = os.clock()
	for _, model in ipairs(seamModels()) do
		local s = nodeState(model)
		if s.respawnAt > 0 and now >= s.respawnAt then
			s.respawnAt = 0
			s.hits = {}
			-- Back to a fresh seam: the strike counter, the stage, the break face and the paid flag all reset,
			-- so the next break takes the full hits again and pays its Shards and guide count again.
			model:SetAttribute('MineStr', 0)
			model:SetAttribute('Stage', 0)
			-- Pass 8 round 17: regrow clears the ore-node DamageStage contract too.
			model:SetAttribute('DamageStage', 0)
			model:SetAttribute('StageName', 'INTACT')
			model:SetAttribute('PaidDust', nil)
			model:SetAttribute('LastHitPoints', nil)
			local cracks = model:FindFirstChild('Cracks')
			if cracks then
				cracks:Destroy()
			end
			setSpent(model, false)
		end
	end
end

-- Pass 12 round 2: put a seam back in play when a deferred rush payout fails, so the player
-- gets the prompt back instead of facing a spent seam with a disabled prompt and no retry.
function MiningService.rearm(model)
	-- Pass 43 round 10: a non-Instance model must not be stamped.
	if typeof(model) ~= "Instance" then
		return
	end
	local s = nodeState(model)
	s.respawnAt = 0
	s.hits = {}
	model:SetAttribute('MineStr', 0)
	model:SetAttribute('Stage', 0)
	model:SetAttribute('StageName', 'INTACT')
	model:SetAttribute('PaidDust', nil)
	model:SetAttribute('LastHitPoints', nil)
	local cracks = model:FindFirstChild('Cracks')
	if cracks then
		cracks:Destroy()
	end
	setSpent(model, false)
end

-- Called by the physical strike before the first chip hides a shard, so the fresh look is captured.
function MiningService.remember(model)
	-- Pass 28 round 19: a non-Instance model must not be walked for descendants.
	if typeof(model) ~= "Instance" then
		return
	end
	local s = nodeState(model)
	rememberLook(model, s)
end

-- Test hook: lets a Studio session fire one hit without a real prompt press.
function MiningService._hit(player, model, quiet)
	onPrompt(player, model, quiet)
end

return MiningService