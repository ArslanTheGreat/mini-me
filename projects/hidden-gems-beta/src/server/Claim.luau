--!nonstrict
-- ServerScriptService/BetaServer/Claim
-- The claim: a row of small plots past the shop. A player claims one for free, the sign post shows
-- the owner's name, the best gem and the best girl, a three-tier shelf shows them to everyone, the
-- shelf pays a small Shards trickle while the owner plays, a hoist arm rises with each payment, and up
-- to eight hours of trickle wait for the owner while they are away.
-- Nothing here touches the seams, the rush, the chain, the creatures, the girls or the HUD.

local Players = game:GetService("Players")
local TweenService = game:GetService("TweenService")
local DataStoreService = game:GetService("DataStoreService")

-- A core carries gradeName ('I' to 'V') and grade (1 to 5). Reading the number against names never
-- matched, so the rule is shared with Shop in one pure module.
local GradeLabel = require(game:GetService("ReplicatedStorage"):WaitForChild("Shared"):WaitForChild("GradeLabel"))

local Claim = {}

Claim.PLOT_COUNT = 6
Claim.PLOT_SIZE = 20
local Config = require(game:GetService("ReplicatedStorage"):WaitForChild("Shared"):WaitForChild("Config"))
local Economy = Config.economy

Claim.TRICKLE_CAP = Economy.claimTrickleCap -- Shards per minute, never more
Claim.OFFLINE_CAP = Economy.claimOfflineCapHours * 3600 -- hours of trickle at most
Claim.PAY_EVERY = 30

local STORE = "HiddenGemsBetaClaim1"
local store = nil
local holder = nil
local plots = {}
local byPlayer = {}
local lastSeen = {}
local savedOwner = {}

-- Pass 53: the control hooks act only for the owner or a devAllow tester, never the first normal player.
local function controlPlayer()
	for _, p in ipairs(Players:GetPlayers()) do
		if type(Config.devAllow) == "table" and Config.devAllow[p.UserId] == true then
			return p
		end
	end
	return nil
end
local controlAt = 0
local function controlReady()
	local now = os.clock()
	if now - controlAt < 0.25 then
		return false
	end
	controlAt = now
	return true
end

local function corner()
	return Enum.Material.SmoothPlastic
end

local function part(parent, name, size, cf, colour, material, extra)
	if typeof(parent) ~= "Instance" or type(name) ~= "string" or typeof(size) ~= "Vector3" or typeof(cf) ~= "CFrame"
		or typeof(colour) ~= "Color3" or (material ~= nil and typeof(material) ~= "EnumItem")
		or (extra ~= nil and type(extra) ~= "table")
		or size.X ~= size.X or size.Y ~= size.Y or size.Z ~= size.Z
		or math.abs(size.X) == math.huge or math.abs(size.Y) == math.huge or math.abs(size.Z) == math.huge
		or cf.X ~= cf.X or cf.Y ~= cf.Y or cf.Z ~= cf.Z
		or math.abs(cf.X) == math.huge or math.abs(cf.Y) == math.huge or math.abs(cf.Z) == math.huge then
		return nil
	end
	local p = Instance.new("Part")
	p.Name = name
	p.Size = size
	p.CFrame = cf
	p.Color = colour
	p.Material = material or corner()
	p.Anchored = true
	p.CanCollide = false
	p.CanQuery = false
	p.CanTouch = false
	p.CastShadow = false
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

local function board(parent, name, size, cf, faces, lines)
	local b = part(parent, name, size, cf, Color3.fromRGB(26, 22, 18), Enum.Material.SmoothPlastic, { CanQuery = true })
	for _, face in ipairs(faces) do
		local gui = Instance.new("SurfaceGui")
		gui.Name = "Text"
		gui.Face = face
		-- Pass 50: hold 320 px high and derive width from the board face, so a thin or wide board keeps
		-- the text aspect right; unlit so it stays readable at night.
		local canvasH = 320
		gui.CanvasSize = Vector2.new(math.round(canvasH * b.Size.X / math.max(b.Size.Y, 0.1)), canvasH)
		gui.LightInfluence = 0
		gui.Parent = b
		local list = Instance.new("Frame")
		list.BackgroundTransparency = 1
		-- Pass 50: inset the list so long names and trickle lines never touch or clip on the board edge.
		list.Size = UDim2.fromScale(0.94, 1)
		list.Position = UDim2.fromScale(0.03, 0)
		list.Parent = gui
		local layout = Instance.new("UIListLayout")
		layout.FillDirection = Enum.FillDirection.Vertical
		layout.Padding = UDim.new(0, 4)
		layout.SortOrder = Enum.SortOrder.LayoutOrder
		layout.VerticalAlignment = Enum.VerticalAlignment.Center
		layout.Parent = list
		local out = {}
		for index, spec in ipairs(lines) do
			local label = Instance.new("TextLabel")
			label.Name = "Line" .. index
			label.LayoutOrder = index
			label.BackgroundTransparency = 1
			label.Size = UDim2.new(1, 0, 0, spec.height or 60)
			label.Font = spec.font or Enum.Font.GothamBold
			label.TextScaled = true
			label.TextXAlignment = spec.align or Enum.TextXAlignment.Center
			label.TextColor3 = spec.color or Color3.fromRGB(240, 236, 226)
			label.Text = spec.text or ""
			label.Parent = list
			table.insert(out, label)
		end
		_ = out
	end
	return b
end

local function setLine(signBoard, index: number, text: string, colour: Color3?)
	if not signBoard then
		return
	end
	if typeof(signBoard) ~= "Instance" or type(index) ~= "number" or index ~= index or math.abs(index) == math.huge or type(text) ~= "string" then
		return
	end
	for _, d in ipairs(signBoard:GetDescendants()) do
		if d:IsA("TextLabel") and d.Name == "Line" .. index then
			d.Text = text
			-- Pass 50: nil colour resets the default light ink instead of keeping a stale colour.
			d.TextColor3 = colour or Color3.fromRGB(240, 236, 226)
		end
	end
end

-- ---------------------------------------------------------------- where the plots go
local function scanSpots(): { Vector3 }
	local rp = RaycastParams.new()
	rp.FilterType = Enum.RaycastFilterType.Exclude
	-- Pass 47: the scan ray ignored CanCollide, so it could choose a non-collidable awning or slab as
	-- the plot ground and the collidable plot pad would sit on it in open air. Respect collision.
	rp.RespectCanCollide = true
	rp.FilterDescendantsInstances = { holder, workspace:FindFirstChild("BETA_Nodes"), workspace:FindFirstChild("TownFolk") }
	local op = OverlapParams.new()
	op.FilterType = Enum.RaycastFilterType.Exclude
	op.RespectCanCollide = true
	op.FilterDescendantsInstances = rp.FilterDescendantsInstances
	local found = {}
	for x = 4210, 4520, 5 do
		for z = 650, 826, 5 do
			local hit = workspace:Raycast(Vector3.new(x, 40, z), Vector3.new(0, -70, 0), rp)
			if hit and hit.Position.Y > -1 and hit.Position.Y < 4 then
				local box = workspace:GetPartBoundsInBox(CFrame.new(x, hit.Position.Y + 5, z), Vector3.new(17, 10, 17), op)
				local tall = 0
				for _, other in ipairs(box) do
					if other:IsA("BasePart") and other.Size.Y > 2 then
						tall += 1
					end
				end
				-- Pass 46: check the whole plot footprint, not only its centre, so a pad cannot be placed
				-- with a corner hanging over a drop.
				local okFoot = true
				if hit then
					for _, off in ipairs({ { -1, -1 }, { -1, 1 }, { 1, -1 }, { 1, 1 } }) do
						local fx = x + off[1] * (Claim.PLOT_SIZE / 2 - 1)
						local fz = z + off[2] * (Claim.PLOT_SIZE / 2 - 1)
						local fh = workspace:Raycast(Vector3.new(fx, hit.Position.Y + 6, fz), Vector3.new(0, -12, 0), rp)
						if not fh or math.abs(fh.Position.Y - hit.Position.Y) > 1.5 then
							okFoot = false
							break
						end
					end
				end
				if tall == 0 and okFoot then
					table.insert(found, Vector3.new(x, hit.Position.Y, z))
				end
			end
		end
	end
	-- a row: greedy, keep the spacing, and stay on one band so the plots line up
	local row = {}
	for _, spot in ipairs(found) do
		local ok = true
		for _, other in ipairs(row) do
			if (other - spot).Magnitude < Claim.PLOT_SIZE + 2 then
				ok = false
				break
			end
		end
		for _, other in ipairs(row) do
			if math.abs(other.Z - spot.Z) > 12 then
				ok = false
				break
			end
		end
		if ok then
			table.insert(row, spot)
		end
		if #row >= Claim.PLOT_COUNT then
			break
		end
	end
	return row
end

-- ---------------------------------------------------------------- one plot
local function buildPlot(index: number, centre: Vector3)
	local model = Instance.new("Model")
	model.Name = "Claim_" .. index
	local base = CFrame.new(centre + Vector3.new(0, 0, 0))
	local half = Claim.PLOT_SIZE / 2

	-- a soft stone pad, so the plot reads as a plot from the street
	-- Pass 46: the pad is a drawn 0.4 slab but had no collision, so feet sank through it.
	part(model, "Pad", Vector3.new(Claim.PLOT_SIZE, 0.4, Claim.PLOT_SIZE), base + Vector3.new(0, 0.2, 0),
		Color3.fromRGB(212, 202, 186), Enum.Material.Slate, { CanCollide = true, CanQuery = true })

	-- low fence: corner posts stand, rails lie low and do not collide
	for _, cornerSpec in ipairs({
		{ -half, -half }, { half, -half }, { -half, half }, { half, half },
	}) do
		part(model, "Fence post", Vector3.new(0.8, 2.6, 0.8), base + Vector3.new(cornerSpec[1], 1.3, cornerSpec[2]),
			Color3.fromRGB(150, 112, 68), Enum.Material.WoodPlanks, { CanCollide = true, CanQuery = true })
	end
	for _, rail in ipairs({
		{ 0, -half, Claim.PLOT_SIZE, 0.35 }, { 0, half, Claim.PLOT_SIZE, 0.35 },
	}) do
		-- Pass 46: rails were drawn but did not collide, so a body walked through the fence.
		part(model, "Fence rail", Vector3.new(rail[3], 0.3, 0.25), base + Vector3.new(rail[1], 1.2, rail[2]),
			Color3.fromRGB(178, 136, 84), Enum.Material.WoodPlanks, { CanCollide = true, CanQuery = true })
	end
	for _, rail in ipairs({
		{ -half, 0 }, { half, 0 },
	}) do
		part(model, "Fence rail", Vector3.new(0.25, 0.3, Claim.PLOT_SIZE), base + Vector3.new(rail[1], 1.2, rail[2]),
			Color3.fromRGB(178, 136, 84), Enum.Material.WoodPlanks, { CanCollide = true, CanQuery = true })
	end

	-- the shelf: three tiers, six sockets, two per tier
	local shelfAt = (base * CFrame.new(-3.6, 0, 2.6)).Position
	for tier = 1, 3 do
		local y = 0.9 + (tier - 1) * 1.5
		part(model, "Shelf tier", Vector3.new(6.4, 0.25, 1.9), CFrame.new(shelfAt + Vector3.new(0, y, 0)),
			Color3.fromRGB(126, 92, 58), Enum.Material.WoodPlanks)
		for _, side in ipairs({ -1.5, 1.5 }) do
			part(model, "Shelf back", Vector3.new(2.6, 1.3, 0.2), CFrame.new(shelfAt + Vector3.new(side, y + 0.5, 0.85)),
				Color3.fromRGB(92, 68, 44), Enum.Material.WoodPlanks)
		end
	end
	for _, side in ipairs({ -1, 1 }) do
		part(model, "Shelf post", Vector3.new(0.3, 5.2, 0.3), CFrame.new(shelfAt + Vector3.new(side * 3.3, 2.6, 0)),
			Color3.fromRGB(110, 80, 50), Enum.Material.WoodPlanks)
	end

	-- the hoist: two uprights, a crossbar and an arm that rises
	local hoistAt = base * CFrame.new(4.2, 0, -3.4)
	for _, side in ipairs({ -1, 1 }) do
		part(model, "Hoist post", Vector3.new(0.7, 8.6, 0.7), hoistAt + Vector3.new(side * 1.8, 4.3, 0),
			Color3.fromRGB(96, 74, 58), Enum.Material.WoodPlanks, { CanCollide = true, CanQuery = true })
	end
	part(model, "Hoist bar", Vector3.new(4.6, 0.6, 0.6), hoistAt + Vector3.new(0, 8.6, 0),
		Color3.fromRGB(120, 92, 70), Enum.Material.WoodPlanks)
	-- the arm pivots at its inboard end, so a payment really lifts its tip and the hook
	local armPivot = Vector3.new(hoistAt.Position.X - 1.1, hoistAt.Position.Y + 8.4, hoistAt.Position.Z)
	local armBase = CFrame.new(armPivot) * CFrame.Angles(0, 0, math.rad(-2)) * CFrame.new(3.7, 0, 0)
	local arm = part(model, "Hoist arm", Vector3.new(7.4, 0.5, 0.6), armBase,
		Color3.fromRGB(168, 128, 84), Enum.Material.WoodPlanks)
	local hook = part(model, "Hoist hook", Vector3.new(0.7, 0.7, 0.7), hoistAt + Vector3.new(6.2, 6.9, 0),
		Color3.fromRGB(212, 186, 120), Enum.Material.Metal)
	local rope = part(model, "Hoist rope", Vector3.new(0.12, 0.78, 0.12), hoistAt + Vector3.new(6.2, 7.64, 0),
		Color3.fromRGB(60, 52, 44), Enum.Material.SmoothPlastic)

	-- the sign post, with the owner board
	local signAt = base * CFrame.new(0, 0, -half + 1.4)
	-- Pass 50: the post stood in the pass 48 claim prompt radius with collision and query on, so it could
	-- block a player and a prompt ray. It also ran up through the board face. Stop it at the board bottom.
	local signY, signHeight = 8.2, 4.5
	local postHeight = signY - signHeight / 2
	local post = part(model, "Sign post", Vector3.new(0.8, postHeight, 0.8), signAt + Vector3.new(0, postHeight / 2, 0),
		Color3.fromRGB(150, 112, 68), Enum.Material.WoodPlanks)
	post.CanCollide = false
	post.CanQuery = false
	local sign = board(model, "Sign board", Vector3.new(9, signHeight, 0.3), signAt + Vector3.new(0, signY, 0),
		{ Enum.NormalId.Front, Enum.NormalId.Back }, {
			{ text = "PLOT " .. index .. " - UNCLAIMED", height = 74, color = Color3.fromRGB(255, 236, 190) },
			{ text = "step on the pad to claim", height = 46, font = Enum.Font.GothamMedium, color = Color3.fromRGB(196, 208, 220) },
			{ text = "", height = 42, font = Enum.Font.GothamMedium, color = Color3.fromRGB(255, 214, 120) },
			{ text = "", height = 42, font = Enum.Font.GothamMedium, color = Color3.fromRGB(180, 230, 200) },
		})

	-- thick tap pads, because a prompt on a thin part never reaches the client here
	local claimPad = part(model, "Claim pad", Vector3.new(8, 0.4, 5), base + Vector3.new(0, 0.2, -half - 3),
		Color3.fromRGB(226, 196, 140), Enum.Material.WoodPlanks, { CanCollide = true, CanQuery = true, CanTouch = true })
	local claimPrompt = Instance.new("ProximityPrompt")
	claimPrompt.Name = "ClaimPrompt"
	claimPrompt.ActionText = "Claim plot"
	claimPrompt.ObjectText = "Plot " .. index
	claimPrompt.HoldDuration = 0
	-- Pass 48: a 14-stud radius reached the neighbouring collect pad and beyond. The claim pad is
	-- 8 x 5, so 6 studs covers it without carrying to the collect pad.
	claimPrompt.MaxActivationDistance = 6
	claimPrompt.RequiresLineOfSight = false
	claimPrompt.Parent = claimPad

	local collectPad = part(model, "Collect pad", Vector3.new(4, 0.4, 3), base + Vector3.new(6.0, 0.2, -half - 3),
		Color3.fromRGB(255, 214, 120), Enum.Material.WoodPlanks, { CanCollide = true, CanQuery = true, CanTouch = true })
	local collectPrompt = Instance.new("ProximityPrompt")
	collectPrompt.Name = "CollectPrompt"
	collectPrompt.ActionText = "Collect"
	collectPrompt.ObjectText = "Offline Shards"
	collectPrompt.HoldDuration = 0
	-- Pass 48: a 14-stud radius reached the claim pad. The collect pad is 4 x 3, so 4 studs
	-- covers it without carrying to the claim pad.
	collectPrompt.MaxActivationDistance = 4
	collectPrompt.RequiresLineOfSight = false
	collectPrompt.Enabled = false
	collectPrompt.Parent = collectPad

	model.Parent = holder

	local plot = {
		index = index,
		base = base,
		model = model,
		shelfAt = shelfAt,
		sign = sign,
		arm = arm,
		hook = hook,
		rope = rope,
		claimPrompt = claimPrompt,
		collectPrompt = collectPrompt,
		owner = nil,
		ownerName = nil,
		rate = 0,
		pending = 0,
		slots = {},
		armBase = armBase,
		armPivot = armPivot,
	}
	table.insert(plots, plot)

	local promptAt = setmetatable({}, { __mode = "k" })
	claimPrompt.Triggered:Connect(function(player)
		if typeof(player) ~= "Instance" or not player:IsA("Player") then
			return
		end
		local now = os.clock()
		if promptAt[player] and now - promptAt[player] < 0.3 then
			return
		end
		promptAt[player] = now
		Claim.claim(player, plot)
	end)
	collectPrompt.Triggered:Connect(function(player)
		if typeof(player) ~= "Instance" or not player:IsA("Player") then
			return
		end
		local now = os.clock()
		if promptAt[player] and now - promptAt[player] < 0.3 then
			return
		end
		promptAt[player] = now
		Claim.collect(player, plot)
	end)
	return plot
end

-- ---------------------------------------------------------------- the shelf
local GRADE_COLOURS = {
	C = Color3.fromRGB(206, 212, 214),
	B = Color3.fromRGB(138, 206, 120),
	A = Color3.fromRGB(78, 224, 230),
	S = Color3.fromRGB(176, 132, 242),
	SS = Color3.fromRGB(255, 255, 255),
}
local GRADES = { "C", "B", "A", "S", "SS" }

local function bestGem(player: Player)
	local ok, Save = pcall(function()
		return require(script.Parent:WaitForChild("Save", 5))
	end)
	if not ok or not Save then
		return nil
	end
	local profile = nil
	pcall(function()
		profile = Save.profile(player)
	end)
	if type(profile) ~= "table" or type(profile.cores) ~= "table" then
		return nil
	end
	local best, bestRung = nil, 0
	for _, core in ipairs(profile.cores) do
		local grade = GradeLabel.of(core)
		local rung = 0
		for i, name in ipairs({ "I", "II", "III", "IV", "V" }) do
			if grade == name then
				rung = i
			end
		end
		if rung >= bestRung then
			best, bestRung = core, rung
		end
	end
	return best, bestRung
end

local function bestGirl(player: Player)
	local ok, DeepWell = pcall(function()
		return require(script.Parent:WaitForChild("DeepWell"))
	end)
	if not ok or not DeepWell then
		return nil
	end
	local state = nil
	pcall(function()
		state = DeepWell.state(player)
	end)
	if type(state) ~= "table" or type(state.collection) ~= "table" or type(DeepWell.GIRLS) ~= "table" then
		return nil
	end
	for _, girl in ipairs(DeepWell.GIRLS) do
		if type(girl) == "table" and (state.collection[girl.id] or 0) > 0 then
			return girl
		end
	end
	return nil
end

local function clearShelf(plot)
	for _, slot in ipairs(plot.slots) do
		if slot and slot.Parent then
			slot:Destroy()
		end
	end
	plot.slots = {}
end

local function addSlot(plot, tier: number, side: number, kind: string, colour: Color3)
	local at = plot.shelfAt + Vector3.new(side, 1.025 + (tier - 1) * 1.5, 0)
	local holderSlot = Instance.new("Model")
	holderSlot.Name = "Slot"
	local gemPart = part(holderSlot, "Gem", Vector3.new(1.2, 1.2, 1.2), CFrame.new(at + Vector3.new(0, 0.6, 0)),
		colour, Enum.Material.Neon)
	gemPart.Shape = Enum.PartType.Ball
	gemPart.CanQuery = true
	if kind == "girl" then
		part(holderSlot, "Body", Vector3.new(1.1, 1.6, 0.7), CFrame.new(at + Vector3.new(0, 0.9, 0)),
			colour, Enum.Material.SmoothPlastic, { CanQuery = true })
		local head = part(holderSlot, "Head", Vector3.new(0.8, 0.8, 0.8), CFrame.new(at + Vector3.new(0, 2.0, 0)),
			Color3.fromRGB(232, 196, 168), Enum.Material.SmoothPlastic, { CanQuery = true })
		_ = head
	end
	local light = Instance.new("PointLight")
	light.Color = colour
	light.Range = 10
	light.Brightness = 0.8
	light.Parent = gemPart
	holderSlot.Parent = plot.model
	table.insert(plot.slots, holderSlot)
end

local function refreshShelf(plot)
	clearShelf(plot)
	local rate = 0
	local gem, rung = nil, 0
	local girl = nil
	local player = nil
	for _, p in ipairs(Players:GetPlayers()) do
		if plot.owner and p.UserId == plot.owner then
			player = p
		end
	end
	if player then
		gem, rung = bestGem(player)
		girl = bestGirl(player)
	end
	-- top tier: the best gem, if there is one
	if gem then
		local letter = GRADES[math.clamp(rung, 1, #GRADES)]
		addSlot(plot, 1, -1.5, "gem", GRADE_COLOURS[letter] or GRADE_COLOURS.C)
		rate += 0.4 * math.clamp(rung, 1, 5)
	end
	-- middle tier: the best girl
	if girl then
		addSlot(plot, 2, -1.5, "girl", girl.accent)
		rate += 1.2
	end
	-- bottom tier: a second gem look, so an empty plot still shows what a shelf can hold
	addSlot(plot, 3, -1.5, "gem", GRADE_COLOURS.B)
	rate = math.min(Claim.TRICKLE_CAP, 1 + rate)
	plot.rate = rate
	-- the sign carries what is on the shelf, so a passer by reads the best gem and the best girl
	if plot.sign then
		if gem then
			local letter = GRADES[math.clamp(rung, 1, #GRADES)]
			setLine(plot.sign, 2, tostring(gem.label or string.format("grade %s core", letter)),
				Color3.fromRGB(196, 208, 220))
		else
			setLine(plot.sign, 2, "shelf of finds", Color3.fromRGB(196, 208, 220))
		end
		if girl then
			setLine(plot.sign, 4, "girl " .. tostring(girl.name), Color3.fromRGB(180, 230, 200))
		else
			setLine(plot.sign, 4, "", nil)
		end
	end
	return rate
end

-- ---------------------------------------------------------------- claiming
local function savePlot(plot)
	if not Config.savePlots or not store then
		return
	end
	pcall(function()
		store:SetAsync("plot_" .. plot.index, { owner = plot.owner, name = plot.ownerName, last = os.time() })
	end)
end

-- Plot persistence sits behind one value, Config.savePlots. It is false for now, so Studio keeps
-- working without DataStore, and the owner turns saving on by changing that one line.
function Claim.restorePlots()
	if not (Config.savePlots and store) then
		print("[Claim] plot saving is off (Config.savePlots = false); plots live for this session only")
		return
	end
	local restored = 0
	for _, plot in ipairs(plots) do
		local ok, saved = pcall(function()
			return store:GetAsync("plot_" .. plot.index)
		end)
		if ok and type(saved) == "table" and saved.owner then
			if type(saved.owner) ~= "number" and type(saved.owner) ~= "string" then
				saved.owner = "0"
			end
			local owner = tonumber(saved.owner)
			if owner and owner == math.floor(owner) and owner > 0 and owner <= 9007199254740992 then
				saved.owner = owner
				if type(saved.name) ~= "string" or saved.name == "" then
					saved.name = "Miner"
				end
				if type(saved.last) ~= "number" and type(saved.last) ~= "string" then
					saved.last = "0"
				end
				local last = tonumber(saved.last)
				if last == nil or last ~= last or last == math.huge or last == -math.huge or last <= 0 then
					last = os.time()
				end
				if last > os.time() then
					last = os.time()
				end
				saved.last = last
				plot.owner = saved.owner
				plot.ownerName = saved.name
				lastSeen[saved.owner] = saved.last or os.time()
				-- Pass 48: a restored owned plot kept the Claim plot prompt and the UNCLAIMED sign
				-- while the owner was offline. Close the prompt and show the owner line.
				if plot.claimPrompt then
					plot.claimPrompt.Enabled = false
				end
				if plot.collectPrompt then
					plot.collectPrompt.Enabled = false
				end
				setLine(plot.sign, 1, saved.name .. " - PLOT " .. plot.index, Color3.fromRGB(255, 236, 190))
				restored += 1
			end
		end
	end
	print(string.format("[Claim] plots restored from DataStore: %d of %d", restored, #plots))
end

function Claim.claim(player: Player, plot)
	if typeof(player) == "Instance" and not player:IsA("Player") then
		return false
	end
	if not player or typeof(player) ~= "Instance" or type(plot) ~= "table" then
		return false
	end
	if type(plot.index) ~= "number" or plot.index ~= plot.index or math.abs(plot.index) == math.huge then
		return false
	end
	if plot.owner and plot.owner ~= player.UserId then
		return false
	end
	if plot.owner == player.UserId then
		return false
	end
	for _, other in ipairs(plots) do
		if other.owner == player.UserId then
			return false
		end
	end
	plot.owner = player.UserId
	plot.ownerName = player.DisplayName
	byPlayer[player] = plot
	savedOwner[plot.index] = { owner = player.UserId, name = player.DisplayName }
	if plot.claimPrompt then
		plot.claimPrompt.Enabled = false
	end
	setLine(plot.sign, 1, plot.ownerName .. " - PLOT " .. plot.index, Color3.fromRGB(255, 236, 190))
	local rate = refreshShelf(plot)
	setLine(plot.sign, 3, string.format("trickle %.1f Shards a minute", rate), Color3.fromRGB(255, 214, 120))
	savePlot(plot)
	player:SetAttribute("Claim_Index", plot.index)
	player:SetAttribute("Claim_Rate", rate)
	player:SetAttribute("Claim_Pending", 0)
	if plot.collectPrompt then
		plot.collectPrompt.Enabled = false
	end
	print(string.format("[Claim] %s claimed plot %d at %.0f,%.0f,%.0f, trickle %.1f Shards a minute (cap %d)", player.Name,
		plot.index, plot.base.Position.X, plot.base.Position.Y, plot.base.Position.Z, rate, Claim.TRICKLE_CAP))
	return true
end

-- ---------------------------------------------------------------- the trickle and the hoist
local function payTrickle(plot)
	if not plot.owner then
		return
	end
	local amount = plot.rate * (Claim.PAY_EVERY / 60)
	local player = nil
	for _, p in ipairs(Players:GetPlayers()) do
		if p.UserId == plot.owner then
			player = p
		end
	end
	if not player then
		plot.pending = math.min(plot.pending + amount, plot.rate * (Claim.OFFLINE_CAP / 60))
		return
	end
	local ok, total = pcall(function()
		local DeepWell = require(script.Parent:WaitForChild("DeepWell"))
		return DeepWell.addDust(player, amount)
	end)
	_ = total
	-- the hoist arm rises with the payment, then settles back
	local goal = CFrame.new(plot.armPivot) * CFrame.Angles(0, 0, math.rad(16)) * CFrame.new(3.7, 0, 0)
	local tipBase = plot.armBase.Position.Y
	local tipUp = goal.Position.Y
	TweenService:Create(plot.arm, TweenInfo.new(0.45, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), {
		CFrame = goal,
	}):Play()
	local hookGoal = goal * CFrame.new(3.6, -1.6, 0)
	local ropeGoal = goal * CFrame.new(3.6, -0.6, 0)
	TweenService:Create(plot.hook, TweenInfo.new(0.45, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), {
		CFrame = hookGoal,
	}):Play()
	TweenService:Create(plot.rope, TweenInfo.new(0.45, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), {
		CFrame = ropeGoal,
	}):Play()
	task.delay(2.4, function()
		if plot.arm.Parent then
			TweenService:Create(plot.arm, TweenInfo.new(1.4, Enum.EasingStyle.Sine), { CFrame = plot.armBase }):Play()
			TweenService:Create(plot.hook, TweenInfo.new(1.4, Enum.EasingStyle.Sine), {
				CFrame = plot.armBase * CFrame.new(3.6, -1.6, 0),
			}):Play()
			TweenService:Create(plot.rope, TweenInfo.new(1.4, Enum.EasingStyle.Sine), {
				CFrame = plot.armBase * CFrame.new(3.6, -0.6, 0),
			}):Play()
		end
	end)
	print(string.format("[Claim] plot %d paid %.2f Shards (%.1f a minute), hoist arm from y %.1f to y %.1f, hook y %.1f",
		plot.index, amount, plot.rate, tipBase, tipUp, hookGoal.Position.Y))
	_ = ok
end

function Claim.payNow(index: number?)
	if index ~= nil and (type(index) ~= "number" or index ~= index or index == math.huge or index == -math.huge or index ~= math.floor(index)) then
		return "bad index"
	end
	for _, plot in ipairs(plots) do
		if not index or plot.index == index then
			payTrickle(plot)
		end
	end
	return "paid"
end

-- ---------------------------------------------------------------- offline crew
local function setPendingText(plot)
	if not plot.owner then
		return
	end
	local pid = plot.owner
	local player = nil
	for _, p in ipairs(Players:GetPlayers()) do
		if p.UserId == pid then
			player = p
		end
	end
	-- Pass 48: the collect prompt showed on plots with no owner online, and 0.5 to 0.99 pending
	-- showed "Collect 0". Enable it only for an online owner and only for a whole Shard.
	if plot.pending and math.floor(plot.pending) >= 1 then
		local hours = math.min(8, plot.pending / math.max(0.1, plot.rate * 60))
		local text = string.format("%.0f h of Shards waiting: %d", math.max(1, math.floor(hours + 0.5)), math.floor(plot.pending))
		setLine(plot.sign, 4, text, Color3.fromRGB(180, 230, 200))
		if player then
			player:SetAttribute("Claim_Pending", math.floor(plot.pending))
		end
		if plot.collectPrompt then
			plot.collectPrompt.Enabled = player ~= nil
			plot.collectPrompt.ActionText = "Collect " .. math.floor(plot.pending)
		end
	else
		setLine(plot.sign, 4, "", nil)
		if plot.collectPrompt then
			plot.collectPrompt.Enabled = false
		end
		if player then
			player:SetAttribute("Claim_Pending", 0)
		end
	end
end

function Claim.collect(player: Player, plot)
	if typeof(player) == "Instance" and not player:IsA("Player") then
		return false
	end
	if typeof(player) ~= "Instance" or type(plot) ~= "table" then
		return false
	end
	if not plot.owner or plot.owner ~= player.UserId then
		return false
	end
	-- Pass 48: 0.5 to 0.99 pending enabled "Collect 0" and paid 0. Require a whole Shard.
	if type(plot.pending) ~= "number" or plot.pending ~= plot.pending or plot.pending == math.huge or plot.pending == -math.huge or plot.pending < 1 then
		return false
	end
	local amount = math.floor(plot.pending)
	if amount < 1 then
		return false
	end
	-- Pass 48: pending was cleared before the payout. If DeepWell.addDust failed, the Shards were
	-- lost and the call still said true. Pay first and keep pending on failure.
	local ok, total = pcall(function()
		local DeepWell = require(script.Parent:WaitForChild("DeepWell"))
		return DeepWell.addDust(player, amount)
	end)
	if not ok then
		setPendingText(plot)
		print(string.format("[Claim] %s collect failed, %d Shards kept pending: %s", player.Name, amount, tostring(total)))
		return false
	end
	plot.pending = math.max(0, plot.pending - amount)
	setPendingText(plot)
	-- Pass 48: the HUD pending count stayed at the old number after a successful collect.
	player:SetAttribute("Claim_Pending", 0)
	print(string.format("[Claim] %s collected %d Shards of offline crew, Shards now %s", player.Name, amount, tostring(total)))
	return true
end

-- Test hook: pretend the owner was away for some hours, so the eight hour cap can be printed.
function Claim.simulateReturn(player: Player, hours: number)
	local plot = byPlayer[player]
	if not plot then
		return "no plot"
	end
	if type(hours) ~= "number" or hours ~= hours or hours == math.huge or hours == -math.huge or hours < 0 then
		return "bad hours"
	end
	local capped = math.min(hours, Claim.OFFLINE_CAP / 3600)
	plot.pending = plot.rate * capped * 60
	setPendingText(plot)
	print(string.format("[Claim] plot %d simulated a return after %.1f h: %.1f Shards a minute x %.0f min = %d waiting (cap %d h)",
		plot.index, hours, plot.rate, capped * 60, math.floor(plot.pending), Claim.OFFLINE_CAP / 3600))
	return string.format("pending %d", math.floor(plot.pending))
end

function Claim.report(): string
	local bits = {}
	for _, plot in ipairs(plots) do
		table.insert(bits, string.format("plot %d owner=%s rate=%.1f pending=%d", plot.index,
			tostring(plot.ownerName), plot.rate, math.floor(plot.pending)))
	end
	return table.concat(bits, " | ")
end

-- ---------------------------------------------------------------- the loops
local function onPlayerAdded(player)
	if typeof(player) ~= "Instance" or not player:IsA("Player") then
		return
	end
	if not byPlayer[player] then
		for _, plot in ipairs(plots) do
			if plot.owner == player.UserId then
				byPlayer[player] = plot
				plot.ownerName = player.DisplayName
				plot.claimPrompt.Enabled = false
				setLine(plot.sign, 1, player.DisplayName .. " - PLOT " .. plot.index, Color3.fromRGB(255, 236, 190))
				refreshShelf(plot)
				setLine(plot.sign, 3, string.format("trickle %.1f Shards a minute", plot.rate), Color3.fromRGB(255, 214, 120))
				local ago = math.min(Claim.OFFLINE_CAP, math.max(0, os.time() - (lastSeen[player.UserId] or os.time())))
				if ago > 60 and plot.rate > 0 then
					plot.pending = math.min(Claim.OFFLINE_CAP, ago) / 60 * plot.rate
					setPendingText(plot)
					print(string.format("[Claim] %s came back after %.1f h, %d Shards waiting", player.Name, ago / 3600,
						math.floor(plot.pending)))
				end
				-- Pass 48: a returning owner with pending Shards from a short trip (60 s or less) did
				-- not get the collect prompt turned back on. Refresh the plot text on every join.
				setPendingText(plot)
			end
		end
	end
end

function Claim.start()
	store = nil
	pcall(function()
		store = DataStoreService:GetDataStore(STORE)
	end)
	holder = workspace:FindFirstChild("ClaimPlots")
	if holder then
		holder:Destroy()
	end
	holder = Instance.new("Folder")
	holder.Name = "ClaimPlots"
	holder.Parent = workspace

	plots = {}
	byPlayer = {}
	local spots = scanSpots()
	for index, spot in ipairs(spots) do
		buildPlot(index, spot)
	end
	Claim.restorePlots()
	local doors = {}
	for _, d in ipairs(workspace:GetDescendants()) do
		if d:IsA("BasePart") and (d.Name:find("Door") or d.Name:find("doorway")) then
			table.insert(doors, d)
		end
	end
	for _, plot in ipairs(plots) do
		local nearest, best = "none", 1e9
		for _, d in ipairs(doors) do
			local dist = (d.Position - plot.base.Position).Magnitude
			if dist < best then
				best, nearest = dist, d.Name
			end
		end
		print(string.format("[Claim] plot %d at %.0f,%.0f,%.0f clear of the nearest doorway %s %.0f studs", plot.index,
			plot.base.Position.X, plot.base.Position.Y, plot.base.Position.Z, nearest, best))
	end
	print(string.format("[Claim] %d plots built past the shop, cap %d Shards a minute, offline cap %d h", #plots,
		Claim.TRICKLE_CAP, Claim.OFFLINE_CAP / 3600))

	Players.PlayerAdded:Connect(function(player)
		task.wait(1)
		onPlayerAdded(player)
	end)
	Players.PlayerRemoving:Connect(function(player)
		lastSeen[player.UserId] = os.time()
		local plot = byPlayer[player]
		if plot then
			savePlot(plot)
			-- Pass 48: the collect prompt stayed on screen for other players after the owner left.
			if plot.collectPrompt then
				plot.collectPrompt.Enabled = false
			end
			-- Credit elapsed offline time on return from lastSeen, not the full cap on leave.
			print(string.format("[Claim] %s left, plot %d has %d Shards pending", player.Name, plot.index, math.floor(plot.pending)))
		end
		byPlayer[player] = nil
	end)
	for _, player in ipairs(Players:GetPlayers()) do
		onPlayerAdded(player)
		if byPlayer[player] == nil then
			player:SetAttribute("Claim_Index", 0)
		end
	end

	task.spawn(function()
		while true do
			task.wait(Claim.PAY_EVERY)
			for _, plot in ipairs(plots) do
				if plot.owner then
					payTrickle(plot)
					if plot.pending > 0 then
						setPendingText(plot)
					end
				end
			end
		end
	end)
	-- a small hook so a Studio session can drive the real plots
	local store_ = game:GetService("ServerStorage")
	local previous = store_:FindFirstChild("ClaimControl")
	if previous then
		previous:Destroy()
	end
	local control = Instance.new("Folder")
	control.Name = "ClaimControl"
	local function hook(name, fn)
		local fnObj = Instance.new("BindableFunction")
		fnObj.Name = name
		fnObj.OnInvoke = fn
		fnObj.Parent = control
	end
	hook("Report", function()
		return Claim.report()
	end)
	hook("Claim", function(index)
		if not controlReady() then return "too fast" end
		local player = controlPlayer()
		if not player then
			return "no player"
		end
		return if Claim.claimFor(player, tonumber(index) or 1) then "claimed" else "not claimed"
	end)
	hook("Refresh", function()
		if not controlReady() then return "too fast" end
		local player = controlPlayer()
		local plot = player and byPlayer[player]
		if not plot then
			return "no plot"
		end
		local rate = refreshShelf(plot)
		setLine(plot.sign, 3, string.format("trickle %.1f Shards a minute", rate), Color3.fromRGB(255, 214, 120))
		return string.format("rate %.1f", rate)
	end)
	hook("Pay", function()
		if not controlReady() then return "too fast" end
		for _, plot in ipairs(plots) do
			if plot.owner then
				payTrickle(plot)
			end
		end
		return "paid"
	end)
	hook("Simulate", function(hours)
		if not controlReady() then return "too fast" end
		local player = controlPlayer()
		if not player then
			return "no player"
		end
		return Claim.simulateReturn(player, tonumber(hours) or 8)
	end)
	hook("Collect", function()
		if not controlReady() then return "too fast" end
		local player = controlPlayer()
		local plot = player and byPlayer[player]
		if not plot then
			return "no plot"
		end
		return if Claim.collect(player, plot) then "collected" else "nothing"
	end)
	control.Parent = store_
	print("[Claim] the claim is open")
end

-- Test hook: claim a plot without a real prompt press, and hand it to a player.
function Claim.claimFor(player: Player, index: number)
	for _, plot in ipairs(plots) do
		if plot.index == index then
			return Claim.claim(player, plot)
		end
	end
	return false
end

return Claim

