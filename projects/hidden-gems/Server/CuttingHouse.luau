--!nonstrict
-- ServerScriptService/BetaServer/CuttingHouse
-- The bench at the town centre. One press cuts one core: the core leaves the bag, the Shards
-- arrive, and the profile is written in the same call, so a player who closes the app mid-cut
-- keeps either the core or the pay, never nothing.
--
-- Every rate is read from Config.economy: shardPerCut[tier][gradeName] and glimmerPerSeamCut.

local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Config = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Config"))
local Economy = Config.economy

local CuttingHouse = {}

local holder = nil
local benchPart = nil
local cutting = {}

local function Wallet()
	return require(script.Parent:WaitForChild("Wallet", 5))
end

local function makePart(name, cf, size, colour, material, parent)
	if type(name) ~= "string" or typeof(cf) ~= "CFrame" or typeof(size) ~= "Vector3" or typeof(colour) ~= "Color3" or typeof(material) ~= "EnumItem" or typeof(parent) ~= "Instance" then
		return nil
	end
	local p = Instance.new("Part")
	p.Name = name
	p.Anchored = true
	p.CanCollide = false
	p.CanQuery = false
	p.Color = colour
	p.Material = material
	p.CFrame = cf
	p.Size = size
	p.Parent = parent
	return p
end

local function safeNumber(value, fallback)
	if type(value) ~= "number" and type(value) ~= "string" then
		return fallback
	end
	local n = tonumber(value)
	if n == nil or n ~= n or n == math.huge or n == -math.huge then
		return fallback
	end
	return n
end

-- The grade a core pays: Radiant - Dawn Hold's next cut lifts it by one letter.
function CuttingHouse.gradeNameFor(core, gradeBonus)
	local raw = Config.gradeNames
	local letters = Config.gradeNames or { "I", "II", "III", "IV", "V" }
	letters = if type(raw) == "table" and #raw > 0 then raw else { "I", "II", "III", "IV", "V" }
	local name = if type(core) == "table" and core.gradeName ~= nil then core.gradeName else "I"
	local at = 1
	for index, value in ipairs(letters) do
		if value == tostring(name) then
			at = index
			break
		end
	end
	local step = math.max(0, math.floor(safeNumber(gradeBonus, 0)))
	return letters[math.min(at + step, #letters)] or tostring(name)
end

-- The rate for one core, straight from Config.
function CuttingHouse.rateFor(core, gradeBonus)
	if type(core) ~= "table" then
		return nil
	end
	if type(Economy) ~= "table" or type(Economy.shardPerCut) ~= "table" or #Economy.shardPerCut == 0 then
		return nil
	end
	local rawTier = safeNumber(core.tier, 1)
	if rawTier ~= rawTier or rawTier == math.huge or rawTier == -math.huge then
		rawTier = 1
	end
	local tier = math.clamp(math.floor(rawTier), 1, #Economy.shardPerCut)
	local row = Economy.shardPerCut[tier]
	if not row then
		return nil
	end
	if type(row) ~= "table" then
		return nil
	end
	local shards = row[CuttingHouse.gradeNameFor(core, gradeBonus)]
	if not shards then
		return nil
	end
	local glimmer = 0
	if core.fromKind == "seam" then
		glimmer = Economy.glimmerPerSeamCut
		if type(glimmer) ~= "number" or glimmer ~= glimmer or glimmer == math.huge or glimmer == -math.huge or glimmer < 0 then
			glimmer = 0
		else
			glimmer = math.floor(glimmer)
		end
	end
	return shards, glimmer
end

-- Cut one core. Returns ok and a short result line.
function CuttingHouse.cut(player)
	if typeof(player) == "Instance" and not player:IsA("Player") then
		return false, "no player"
	end
	if typeof(player) ~= "Instance" then
		return false, "no player"
	end
	-- Pass 48: a queued prompt press after death or a teleport could cut with no live body.
	local char = player.Character
	local hum = char and char:FindFirstChildOfClass("Humanoid")
	if not (char and hum and hum.Health > 0) then
		return false, "no character"
	end
	-- Pass 48: one cut flow per player. A second press while the first is saving is refused.
	if cutting[player] then
		return false, "busy"
	end
	cutting[player] = true
	local function done(ok, line)
		cutting[player] = nil
		return ok, line
	end
	-- Pass 88: no Save here at all. The miner owns the core list, so this can never be out of step.
	local Mining = require(script.Parent:WaitForChild("MiningService"))
	local Wallet_ = Wallet()
	local SaveMod = require(script.Parent:WaitForChild("Save", 5))
	local function toast(text)
		SaveMod.toast(player, text)
	end
	local before = #Mining.cores(player)
	local list = Mining.cores(player)
	local globalList = _G.HG_CORES and _G.HG_CORES[player.UserId]
	local pairs_n = 0
	for _ in pairs(list) do
		pairs_n += 1
	end
	local prow = require(script.Parent:WaitForChild("Save", 5)).profile(player).cores
	local prow_n = 0
	for _ in pairs(prow) do
		prow_n += 1
	end
	print(string.format("[Cutting] view cores=%d player=%s uid=%d list=%s n=%d pairs=%d global=%s profile=%s pn=%d",
		before, player.Name, player.UserId, tostring(list), #list, pairs_n, tostring(globalList), tostring(prow), prow_n))
	if before == 0 then
		toast("No cores to cut")
		print(string.format("[Cutting] %s has no cores", player.Name))
		return done(false, "no cores")
	end
	local core = Mining.takeCores(player, 1)
	if not core then
		toast("No cores to cut")
		return done(false, "no cores")
	end
	if type(core) ~= "table" then
		toast("This core cannot be cut yet")
		return done(false, "no core")
	end
	local cutBonus = 0
	if safeNumber(player:GetAttribute("HG_DawnUntil"), 0) > os.clock()
		and player:GetAttribute("HG_DawnCutReady") == true then
		cutBonus = 1
	end
	local shards, glimmer = CuttingHouse.rateFor(core, cutBonus)
	if not shards then
		Mining.addCores(player, core)
		toast("This core cannot be cut yet")
		print("[Cutting] no Config rate for this core")
		return done(false, "no rate")
	end
	local ok = Wallet_.add(player, "shards", shards, "cut " .. tostring(core.label))
	if not ok then
		Mining.addCores(player, core)
		toast("The cut failed, your core is safe")
		print("[Cutting] cut failed, core restored")
		return done(false, "wallet refused")
	end
	-- Pass 48: the seam Glimmer add was not checked. If it failed the cut still reported the
	-- Glimmer and saved. Roll the Shards and core back and refuse the cut.
	if glimmer > 0 then
		local gok = Wallet_.add(player, "glimmer", glimmer, "cut seam " .. tostring(core.label))
		if not gok then
			pcall(function()
				Wallet_.spend(player, "shards", shards, "cut rollback")
			end)
			Mining.addCores(player, core)
			toast("The cut failed, your core is safe")
			print("[Cutting] glimmer refused, cut rolled back and core restored")
			return done(false, "glimmer refused")
		end
	end
	local paidGrade = CuttingHouse.gradeNameFor(core, cutBonus)
	if cutBonus > 0 then
		player:SetAttribute("HG_DawnCutReady", false)
		player:SetAttribute("HG_DawnCutUsed", os.clock())
		print(string.format("[Cutting] %s Dawn Hold: next cut pays one grade higher (%s)", player.Name, paidGrade))
	end
	local line = string.format("Cut %s: +%d Shards%s", tostring(paidGrade), shards,
		if glimmer > 0 then string.format(" +%d Glimmer", glimmer) else "" )
	toast(line)
	-- Pass 92: save the moment the cut lands, so a phone closing the app keeps the wallet.
	local saved = SaveMod.save(player)
	print(string.format("[Cutting] saved after cut: %s ok=%s", player.Name, tostring(saved)))
	player:SetAttribute("Cut_Result", line)
	player:SetAttribute("Cut_ResultAt", os.clock())
	print(string.format("[Cutting] %s cut tier %s grade %s for %d Shards, %d Glimmer, cores left %d, wallet %s",
		player.Name, tostring(core.tier), tostring(core.gradeName), shards, glimmer, #Mining.cores(player), Wallet_.summary(player)))
	pcall(function()
		local okGuide, Guidance = pcall(function()
			return require(script.Parent:WaitForChild("Guidance", 5))
		end)
		if okGuide and Guidance and type(Guidance.coreCut) == "function" then
			Guidance.coreCut(player)
		end
	end)
	return done(true, line)
end

function CuttingHouse.build(solidGroundY)
	holder = workspace:FindFirstChild("HG_CuttingHouse")
	if holder then
		holder:Destroy()
	end
	holder = Instance.new("Model")
	holder.Name = "HG_CuttingHouse"
	holder.Parent = workspace

	local y = safeNumber(solidGroundY, 4)
	local base = CFrame.new(4148, y, 764)
	local wood = Color3.fromRGB(126, 94, 64)
	local dark = Color3.fromRGB(96, 70, 48)
	local rust = Color3.fromRGB(124, 84, 58)
	local brass = Color3.fromRGB(186, 146, 84)
	local stone = Color3.fromRGB(132, 130, 124)

	-- stone plinth, so the bench never sits flush on the ground
	local plinth = makePart("Cutting plinth", base * CFrame.new(0, 0.35, 0), Vector3.new(5.2, 0.7, 3.4), stone, Enum.Material.Slate, holder)
	-- Pass 46: the drawn plinth had no collision, so a body clipped through its base.
	plinth.CanCollide = true
	plinth.CanQuery = true
	benchPart = makePart("Cutting bench", base * CFrame.new(0, 1.4, 0), Vector3.new(4.6, 0.5, 2.8), wood, Enum.Material.WoodPlanks, holder)
	benchPart.CanCollide = true
	benchPart.CanQuery = true
	for _, sx in ipairs({ -1, 1 }) do
		for _, sz in ipairs({ -1, 1 }) do
			local leg = makePart("Cutting leg", base * CFrame.new(sx * 2.0, 0.575, sz * 1.1), Vector3.new(0.4, 1.15, 0.4), dark, Enum.Material.WoodPlanks, holder)
			leg.CanCollide = true
		end
	end
	-- an iron anvil and a chisel block
	makePart("Cutting anvil", base * CFrame.new(-0.9, 2.0, 0), Vector3.new(1.2, 0.7, 0.9), rust, Enum.Material.CorrodedMetal, holder)
	makePart("Cutting block", base * CFrame.new(0.9, 1.85, 0.2), Vector3.new(0.9, 0.4, 0.9), dark, Enum.Material.WoodPlanks, holder)
	makePart("Cutting tray", base * CFrame.new(0.9, 1.72, -0.8), Vector3.new(1.1, 0.14, 0.7), brass, Enum.Material.Metal, holder)
	-- the board over the bench: painted timber, hung on two chains
	makePart("Cutting beam", base * CFrame.new(0, 7.2, -1.3), Vector3.new(4.0, 0.3, 0.4), dark, Enum.Material.WoodPlanks, holder)
	local board = makePart("Cutting board", base * CFrame.new(0, 5.6, -1.3), Vector3.new(3.6, 1.4, 0.2), wood, Enum.Material.WoodPlanks, holder)
	for _, sx in ipairs({ -1.4, 1.4 }) do
		makePart("Cutting chain", base * CFrame.new(sx, 6.6, -1.3), Vector3.new(0.1, 0.9, 0.1), rust, Enum.Material.CorrodedMetal, holder)
	end
	-- Pass 46: the Front face looked south, away from the plaza and street approach north of the
	-- bench. Put the same text on both faces so the sign reads from either side.
	for _, face in ipairs({ Enum.NormalId.Front, Enum.NormalId.Back }) do
		local gui = Instance.new("SurfaceGui")
		gui.Face = face
		-- Pass 50: equal pixels per stud keeps the text aspect right on a thin or resized board; unlit so
		-- it stays readable at night.
		gui.SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud
		gui.PixelsPerStud = 100
		gui.LightInfluence = 0
		gui.Parent = board
		local text = Instance.new("TextLabel")
		-- Pass 50: inset the label so TextScaled never clips the first or last letter on the board edge.
		text.Size = UDim2.fromScale(0.92, 0.78)
		text.Position = UDim2.fromScale(0.04, 0.11)
		text.TextWrapped = false
		text.BackgroundTransparency = 1
		text.Font = Enum.Font.GothamBlack
		text.TextScaled = true
		text.TextColor3 = Color3.fromRGB(38, 34, 40)
		text.Text = "CUTTING HOUSE"
		text.Parent = gui
	end

	local prompt = Instance.new("ProximityPrompt")
	prompt.Name = "CutPrompt"
	prompt.ActionText = "Cut core"
	prompt.ObjectText = "Cutting bench"
	-- Pass 48: a raw hold value could be a string or negative. Keep a finite non-negative hold.
	local cutHold = safeNumber(Economy.cutHoldSeconds, 0.35)
	if cutHold < 0 then
		cutHold = 0.35
	end
	prompt.HoldDuration = cutHold
	prompt.MaxActivationDistance = 12
	-- Pass 48: no line-of-sight test let the bench prompt show through the board and from behind.
	prompt.RequiresLineOfSight = true
	prompt.Parent = benchPart
	local function bondOnCut(player)
		local ok, GirlCards = pcall(function()
			return require(script.Parent:WaitForChild("GirlCards", 5))
		end)
		if ok and GirlCards then
			pcall(function()
				GirlCards.addBond(player, "mica", nil, "cut")
			end)
		end
	end
	local cutAt = {}
	prompt.Triggered:Connect(function(player)
		if typeof(player) ~= "Instance" or not player:IsA("Player") then
			return
		end
		local now = os.clock()
		if cutAt[player] and now - cutAt[player] < cutHold then
			return
		end
		cutAt[player] = now
		local ok = CuttingHouse.cut(player)
		if ok then
			bondOnCut(player)
		end
	end)
	print(string.format("[Cutting] bench built at %.0f,%.0f,%.0f with a %.2f s hold, rate table %d tiers",
		4148, y, 764, cutHold, #Economy.shardPerCut))

	-- Studio test hook, the same pattern as MiningService._hit: fire one cut without a real press
	local control = game:GetService("ServerStorage"):FindFirstChild("CuttingControl")
	if not control then
		control = Instance.new("BindableFunction")
		control.Name = "CuttingControl"
		control.Parent = game:GetService("ServerStorage")
	end
	-- Pass 52: a probe with no player (fresh server, zero players) must answer quietly, not index nil.
	local function probeWho(who)
		local picked = who or game:GetService("Players"):GetPlayers()[1]
		if typeof(picked) == "Instance" and picked:IsA("Player") then
			return picked
		end
		return nil
	end
	-- Pass 53: only the owner or a devAllow tester may drive the control probes, and only at a fixed pace.
	local function probeAllowed(who)
		return who ~= nil and type(Config.devAllow) == "table" and Config.devAllow[who.UserId] == true
	end
	local PROBE_COOLDOWN = 0.25
	local probeAt = {}
	control.OnInvoke = function(action, player, arg)
		-- Pass 89: a probe may not call module functions, because it runs in its own VM with its own _G and
		-- its own profile copy. Mining must start here, in the world, or the bench can never see the cores.
		if type(action) ~= "string" then
			return false, "bad action"
		end
		local gateWho = probeWho(player)
		if gateWho and not probeAllowed(gateWho) then
			return false, "not allowed"
		end
		if gateWho then
			local now = os.clock()
			if probeAt[gateWho] and now - probeAt[gateWho] < PROBE_COOLDOWN then
				return false, "too fast"
			end
			probeAt[gateWho] = now
		end
		if action == "Mine" then
			local who = probeWho(player)
			if not who then return false, "no player" end
			local Mining = require(script.Parent:WaitForChild("PhysicalMining"))
			local c = who.Character
			local r = c and c:FindFirstChild("HumanoidRootPart")
			if not r then
				return false, "no root"
			end
			local target = typeof(arg) == "Vector3" and arg or (r.Position + r.CFrame.LookVector * 5)
			local ok = Mining.strike(who, (target - r.Position).Unit)
			return ok, string.format("cores=%d", #require(script.Parent:WaitForChild("MiningService")).cores(who))
		end
		if action == "Cut" then
			local who = probeWho(player)
			if not who then return false, "no player" end
			local ok, line = CuttingHouse.cut(who)
			if ok then
				local gok, GirlCards = pcall(function()
					return require(script.Parent:WaitForChild("GirlCards", 5))
				end)
				if gok and GirlCards then
					pcall(function()
						GirlCards.addBond(who, "mica", nil, "cut")
					end)
				end
			end
			return tostring(ok) .. " " .. tostring(line)
		end
		if action == "Bond" then
			-- Pass 129: bond through the world's own Cards module, so the reveal remote the client listens to is used
			local who = probeWho(player)
			if not who then return false, "no player" end
			local id = if arg == nil then "tove" elseif type(arg) == "string" then arg else nil
			if not id or #id < 1 or #id > 32 or not string.match(id, "^[%w_]+$") then
				return false, "bad id"
			end
			local Cards = require(script.Parent:WaitForChild("GirlCards", 5))
			local ok, line = pcall(function()
				return Cards.addBond(who, id, 100, "cut")
			end)
			return tostring(ok) .. " " .. tostring(line)
		end
		if action == "SaveNow" then
			local who = probeWho(player)
			if not who then return false, "no player" end
			local ok = require(script.Parent:WaitForChild("Save", 5)).save(who)
			return tostring(ok) .. " " .. tostring(who:GetAttribute("HG_SaveState"))
		end
		if action == "FaceSeam" then
			-- Pass 129: stand the player in front of the tutorial node, so three real clicks can hit one seam
			local who = probeWho(player)
			if not who then return false, "no player" end
			local nodes = workspace:FindFirstChild("BETA_Nodes")
			local char = who.Character
			if not nodes or not char then return false, "no nodes or no character" end
			local best, bestD = nil, math.huge
			for _, m in ipairs(nodes:GetChildren()) do
				if m:IsA("Model") and m:GetAttribute("Kind") == "tutorial" then best = m end
			end
			if not best then
				for _, m in ipairs(nodes:GetChildren()) do
					if m:IsA("Model") then
						local d = (m:GetPivot().Position - char:GetPivot().Position).Magnitude
						if d < bestD then best, bestD = m, d end
					end
				end
			end
			if not best then return false, "no node" end
			local at = best:GetPivot().Position
			char:PivotTo(CFrame.lookAt(at + Vector3.new(0, 3, 8), at))
			print(string.format("[Mining] %s stood in front of %s at %.0f,%.0f,%.0f", who.Name, best.Name, at.X, at.Y, at.Z))
			return true, best.Name
		end
		if action == "LooseCore" then
			-- Pass 128: reveal one core in front of the player, so the cut prompt and the take prompt can be pressed
			local who = probeWho(player)
			if not who then return false, "no player" end
			local kind = if arg == nil then "timber" elseif type(arg) == "string" then arg else nil
			if not kind or #kind < 1 or #kind > 32 or not string.match(kind, "^[%w_]+$") then
				return false, "bad kind"
			end
			local ok, name = require(script.Parent:WaitForChild("PhysicalMining")).looseCore(who, kind)
			return tostring(ok) .. " " .. tostring(name)
		end
		if action == "GiveShards" then
			-- Pass 128: a test hook for the shop, so a Play run can prove a purchase without a long dig
			local who = probeWho(player)
			if not who then return false, "no player" end
			local n = 100
			if arg ~= nil then
				if type(arg) ~= "number" or arg ~= arg or arg == math.huge or arg == -math.huge or arg ~= math.floor(arg) or arg < 1 or arg > 10000 then
					return false, "bad amount"
				end
				n = arg
			end
			local ok, balance = require(script.Parent:WaitForChild("Wallet", 5)).add(who, "shards", n, "test hook")
			return tostring(ok) .. " " .. tostring(balance)
		end
		if action == "GiveCore" then
			-- seeds the bag only; the cut itself still comes from the bench prompt
			local who = probeWho(player)
			if not who then return false, "no player" end
			local Save_ = require(script.Parent:WaitForChild("Save", 5))
			local profile = Save_.profile(who)
			if type(profile) ~= "table" then
				return false, "no profile"
			end
			if type(profile.cores) ~= "table" then
				profile.cores = {}
			end
			if #profile.cores >= 100 then
				return false, "bag full"
			end
			table.insert(profile.cores, { tier = 1, gradeName = "I", fromKind = "seam", name = "Timber core (test)" })
			print(string.format("[Cutting] gave %s a core, bag now %d", who.Name, #profile.cores))
			return tostring(#profile.cores)
		end
		return "unknown"
	end
	return holder
end

local started = false

function CuttingHouse.start()
	if started then
		return
	end
	started = true
	local y = 4
	local ray = RaycastParams.new()
	ray.FilterType = Enum.RaycastFilterType.Exclude
	ray.FilterDescendantsInstances = { workspace:FindFirstChild("HG_CuttingHouse") }
	ray.IgnoreWater = true
	ray.RespectCanCollide = true
	-- the bench must stand on the surface players walk on, so take the highest of the bench spot
	-- and the approach spot: a roof or a floor slab above the bench must not bury it
	local best = nil
	for _, z in ipairs({ 764, 770 }) do
		local hit = workspace:Raycast(Vector3.new(4148, 60, z), Vector3.new(0, -160, 0), ray)
		if hit and (not best or hit.Position.Y > best) then
			best = hit.Position.Y
		end
	end
	if best then
		-- the plaza deck stands about two studs above the ray hit, so the bench sits on the deck
		y = best + 2.0
	end
	local house = CuttingHouse.build(y)
	-- Pass 143: the two-stud deck fudge above left the bench 1.70 studs in the air. The surface under
	-- the house is measured now, and the whole house is set on it. A big gap is ignored, so a house
	-- over a drop keeps the height its builder chose.
	if house then
		local cf, size = house:GetBoundingBox()
		local drop = RaycastParams.new()
		drop.FilterType = Enum.RaycastFilterType.Exclude
		drop.FilterDescendantsInstances = { house }
		drop.IgnoreWater = true
		drop.RespectCanCollide = true
		local hit = workspace:Raycast(Vector3.new(cf.X, cf.Y + size.Y / 2 + 1, cf.Z), Vector3.new(0, -60, 0), drop)
		if hit then
			local gap = (cf.Y - size.Y / 2) - hit.Position.Y
			if math.abs(gap) > 0.15 and math.abs(gap) < 4 then
				house:PivotTo(house:GetPivot() - Vector3.new(0, gap, 0))
				print(string.format("[Cutting] house set down %.2f onto the plaza", gap))
			end
		end
	end
end

return CuttingHouse
