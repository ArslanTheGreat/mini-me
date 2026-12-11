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

local function Save()
	return require(script.Parent:WaitForChild("Save"))
end

local function Wallet()
	return require(script.Parent:WaitForChild("Wallet"))
end

local function makePart(name, cf, size, colour, material, parent)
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

-- The rate for one core, straight from Config.
function CuttingHouse.rateFor(core)
	local tier = math.clamp(math.floor(core.tier or 1), 1, #Economy.shardPerCut)
	local row = Economy.shardPerCut[tier]
	if not row then
		return nil
	end
	local shards = row[core.gradeName or "I"]
	if not shards then
		return nil
	end
	local glimmer = 0
	if core.fromKind == "seam" then
		glimmer = Economy.glimmerPerSeamCut
	end
	return shards, glimmer
end

-- Cut one core. Returns ok and a short result line.
function CuttingHouse.cut(player)
	local Save_ = Save()
	local Wallet_ = Wallet()
	local p = Save_.profile(player)
	local cores = p.cores or {}
	print(string.format("[Cutting] view cores=%d player=%s uid=%d global=%s", #cores, player.Name, player.UserId, tostring(_G.HG_PROFILES ~= nil)))
	if #cores == 0 then
		Save_.toast(player, "No cores to cut")
		print(string.format("[Cutting] %s has no cores", player.Name))
		return false, "no cores"
	end
	local core = cores[#cores]
	local shards, glimmer = CuttingHouse.rateFor(core)
	if not shards then
		Save_.toast(player, "This core cannot be cut yet")
		print(string.format("[Cutting] no Config rate for tier %s grade %s", tostring(core.tier), tostring(core.gradeName)))
		return false, "no rate"
	end
	-- take the core and pay it in the same call, then write the profile at once
	table.remove(cores, #cores)
	local ok = Wallet_.add(player, "shards", shards, "cut " .. tostring(core.label))
	if not ok then
		table.insert(cores, core)
		Save_.toast(player, "The cut failed, your core is safe")
		print(string.format("[Cutting] %s cut failed, core restored", player.Name))
		return false, "wallet refused"
	end
	if glimmer > 0 then
		Wallet_.add(player, "glimmer", glimmer, "cut seam " .. tostring(core.label))
	end
	Save_.push(player)
	local saved = Save_.save(player)
	local line = string.format("Cut %s: +%d Shards%s", tostring(core.gradeName), shards,
		if glimmer > 0 then string.format(" +%d Glimmer", glimmer) else "")
	Save_.toast(player, line)
	player:SetAttribute("Cut_Result", line)
	player:SetAttribute("Cut_ResultAt", os.clock())
	print(string.format("[Cutting] %s cut tier %d grade %s for %d Shards, %d Glimmer, saved=%s, wallet %s",
		player.Name, core.tier, tostring(core.gradeName), shards, glimmer, tostring(saved), Wallet_.summary(player)))
	return true, line
end

function CuttingHouse.build(solidGroundY)
	holder = workspace:FindFirstChild("HG_CuttingHouse")
	if holder then
		holder:Destroy()
	end
	holder = Instance.new("Model")
	holder.Name = "HG_CuttingHouse"
	holder.Parent = workspace

	local y = solidGroundY or 4
	local base = CFrame.new(4148, y, 764)
	local wood = Color3.fromRGB(126, 94, 64)
	local dark = Color3.fromRGB(96, 70, 48)
	local rust = Color3.fromRGB(124, 84, 58)
	local brass = Color3.fromRGB(186, 146, 84)
	local stone = Color3.fromRGB(132, 130, 124)

	-- stone plinth, so the bench never sits flush on the ground
	local plinth = makePart("Cutting plinth", base * CFrame.new(0, 0.35, 0), Vector3.new(5.2, 0.7, 3.4), stone, Enum.Material.Slate, holder)
	plinth.CanCollide = false
	benchPart = makePart("Cutting bench", base * CFrame.new(0, 1.4, 0), Vector3.new(4.6, 0.5, 2.8), wood, Enum.Material.WoodPlanks, holder)
	benchPart.CanCollide = true
	benchPart.CanQuery = true
	for _, sx in ipairs({ -1, 1 }) do
		for _, sz in ipairs({ -1, 1 }) do
			local leg = makePart("Cutting leg", base * CFrame.new(sx * 2.0, 0.9, sz * 1.1), Vector3.new(0.4, 1.8, 0.4), dark, Enum.Material.WoodPlanks, holder)
			leg.CanCollide = true
		end
	end
	-- an iron anvil and a chisel block
	makePart("Cutting anvil", base * CFrame.new(-0.9, 2.0, 0), Vector3.new(1.2, 0.7, 0.9), rust, Enum.Material.CorrodedMetal, holder)
	makePart("Cutting block", base * CFrame.new(0.9, 1.85, 0.2), Vector3.new(0.9, 0.4, 0.9), dark, Enum.Material.WoodPlanks, holder)
	makePart("Cutting tray", base * CFrame.new(0.9, 1.72, -0.8), Vector3.new(1.1, 0.14, 0.7), brass, Enum.Material.Metal, holder)
	-- the board over the bench: painted timber, hung on two chains
	local board = makePart("Cutting board", base * CFrame.new(0, 5.6, -1.3), Vector3.new(3.6, 1.4, 0.2), wood, Enum.Material.WoodPlanks, holder)
	for _, sx in ipairs({ -1.4, 1.4 }) do
		makePart("Cutting chain", base * CFrame.new(sx, 6.6, -1.3), Vector3.new(0.1, 0.9, 0.1), rust, Enum.Material.CorrodedMetal, holder)
	end
	local gui = Instance.new("SurfaceGui")
	gui.Face = Enum.NormalId.Front
	gui.CanvasSize = Vector2.new(360, 140)
	gui.Parent = board
	local text = Instance.new("TextLabel")
	text.Size = UDim2.fromScale(1, 1)
	text.BackgroundTransparency = 1
	text.Font = Enum.Font.GothamBlack
	text.TextScaled = true
	text.TextColor3 = Color3.fromRGB(38, 34, 40)
	text.Text = "CUTTING HOUSE"
	text.Parent = gui

	local prompt = Instance.new("ProximityPrompt")
	prompt.ActionText = "Cut core"
	prompt.ObjectText = "Cutting bench"
	prompt.HoldDuration = Economy.cutHoldSeconds or 0.35
	prompt.MaxActivationDistance = 12
	prompt.RequiresLineOfSight = false
	prompt.Parent = benchPart
	local function bondOnCut(player)
		local ok, GirlCards = pcall(function()
			return require(script.Parent:WaitForChild("GirlCards"))
		end)
		if ok and GirlCards then
			pcall(function()
				GirlCards.addBond(player, "mica", nil, "cut")
			end)
		end
	end
	prompt.Triggered:Connect(function(player)
		local ok = CuttingHouse.cut(player)
		if ok then
			bondOnCut(player)
		end
	end)
	print(string.format("[Cutting] bench built at %.0f,%.0f,%.0f with a %.2f s hold, rate table %d tiers",
		4148, y, 764, prompt.HoldDuration, #Economy.shardPerCut))

	-- Studio test hook, the same pattern as MiningService._hit: fire one cut without a real press
	local control = game:GetService("ServerStorage"):FindFirstChild("CuttingControl")
	if not control then
		control = Instance.new("BindableFunction")
		control.Name = "CuttingControl"
		control.Parent = game:GetService("ServerStorage")
	end
	control.OnInvoke = function(action, player)
		if action == "Cut" then
			local who = player or game:GetService("Players"):GetPlayers()[1]
			local ok, line = CuttingHouse.cut(who)
			if ok then
				local gok, GirlCards = pcall(function()
					return require(script.Parent:WaitForChild("GirlCards"))
				end)
				if gok and GirlCards then
					pcall(function()
						GirlCards.addBond(who, "mica", nil, "cut")
					end)
				end
			end
			return tostring(ok) .. " " .. tostring(line)
		end
		if action == "GiveCore" then
			-- seeds the bag only; the cut itself still comes from the bench prompt
			local who = player or game:GetService("Players"):GetPlayers()[1]
			local Save_ = require(script.Parent:WaitForChild("Save"))
			local profile = Save_.profile(who)
			profile.cores = profile.cores or {}
			table.insert(profile.cores, { tier = 1, gradeName = "I", fromKind = "seam", name = "Timber core (test)" })
			print(string.format("[Cutting] gave %s a core, bag now %d", who.Name, #profile.cores))
			return tostring(#profile.cores)
		end
		return "unknown"
	end
	return holder
end

function CuttingHouse.start()
	local y = 4
	local ray = RaycastParams.new()
	ray.FilterType = Enum.RaycastFilterType.Exclude
	ray.FilterDescendantsInstances = { workspace:FindFirstChild("HG_CuttingHouse") }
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
	CuttingHouse.build(y)
end

return CuttingHouse
