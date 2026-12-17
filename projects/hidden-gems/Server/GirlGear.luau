--!nonstrict
-- ServerScriptService/BetaServer/GirlGear
-- Equipment for the two girls. Three sockets, five grades, one stat each, and a real part on the
-- body so the gear is visible. Mica Vale takes the hands socket (Shards per hit), Pippa Posy takes the head
-- socket (health), and both take the charm (ability charge). A wrong socket is refused with a
-- plain line, the same way the rest of the build talks. Nothing here moves Wellmouth geometry.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local GirlGear = {}

GirlGear.SOCKETS = { "head", "hands", "charm" }
GirlGear.GRADES = { "C", "B", "A", "S", "SS" }
GirlGear.GRADE_COLOURS = {
	C = Color3.fromRGB(206, 212, 214),
	B = Color3.fromRGB(138, 206, 120),
	A = Color3.fromRGB(78, 224, 230),
	S = Color3.fromRGB(176, 132, 242),
	SS = Color3.fromRGB(255, 255, 255),
}
GirlGear.STAT = { head = "health", hands = "Shards per hit", charm = "ability charge" }
-- the plain names, so a player reads "helmet" and "tool" and not a socket id
GirlGear.PART_NAME = { head = "helmet", hands = "tool", charm = "charm" }
-- what one grade is worth in its stat
GirlGear.VALUE = {
	head = { C = 20, B = 40, A = 60, S = 90, SS = 130 },
	hands = { C = 1, B = 1, A = 2, S = 2, SS = 3 },
	charm = { C = 10, B = 20, A = 30, S = 45, SS = 60 },
}
GirlGear.BASE_HEALTH = 100
GirlGear.BASE_CHARGE = 100
-- every girl has the same three sockets; her trade decides how hard each socket works
local GIRL_SOCKETS = {
	miner = { "head", "hands", "charm" },
	fighter = { "head", "hands", "charm" },
}
local GIRL_TRADE = { miner = "hands", fighter = "head" }
local GIRL_BONUS = {
	miner = { head = 0.5, hands = 1, charm = 1 },
	fighter = { head = 1, hands = 0.5, charm = 1 },
}

local inventory = {} -- player -> { head = {items}, hands = {..}, charm = {..} }
local outfits = {} -- player -> { miner = { head = item, ... }, fighter = { ... } }
local lastLook = {} -- girlId -> signature string, so the model is rebuilt only on a change

local function Deep()
	local ok, DeepWell = pcall(function()
		return require(script.Parent:WaitForChild("DeepWell"))
	end)
	if ok then
		return DeepWell
	end
	return nil
end

local function SaveModule()
	local ok, Save = pcall(function()
		return require(script.Parent:WaitForChild("Save"))
	end)
	if ok then
		return Save
	end
	return nil
end

local function bagOf(player: Player)
	local bag = inventory[player]
	if not bag then
		bag = { head = {}, hands = {}, charm = {} }
		inventory[player] = bag
	end
	return bag
end

local function outfitOf(player: Player): any
	local set = outfits[player]
	if not set then
		set = { miner = {}, fighter = {} }
		outfits[player] = set
	end
	return set
end

local function girlById(id: string)
	local DeepWell = Deep()
	if not DeepWell then
		return nil
	end
	for _, girl in ipairs(DeepWell.GIRLS) do
		if girl.id == id then
			return girl
		end
	end
	return nil
end

-- ---------------------------------------------------------------- items
local function makeItem(socket: string, grade: string, source: string)
	local value = (GirlGear.VALUE[socket] or {})[grade] or 0
	local label = string.format("%s %s (%s)", grade, GirlGear.PART_NAME[socket] or socket, string.upper(source))
	return {
		socket = socket,
		grade = grade,
		value = value,
		stat = GirlGear.STAT[socket] or "?",
		label = label,
		source = source,
		colour = GirlGear.GRADE_COLOURS[grade] or GirlGear.GRADE_COLOURS.C,
	}
end

-- Pass 4 round 11: gear lives in profile.gear as plain data. Colour is rebuilt from the grade on load,
-- so the save round trip never carries a Color3.
local function itemSnapshot(item)
	if type(item) ~= "table" then
		return nil
	end
	return {
		socket = item.socket,
		grade = item.grade,
		source = item.source,
		value = item.value,
		effective = item.effective,
		half = item.half == true,
	}
end

local function itemFromSnapshot(raw)
	if type(raw) ~= "table" then
		return nil
	end
	local socket = tostring(raw.socket or "")
	local grade = tostring(raw.grade or "C")
	if not GirlGear.VALUE[socket] or not GirlGear.VALUE[socket][grade] then
		return nil
	end
	return makeItem(socket, grade, tostring(raw.source or "seam"))
end

local function gearSnapshot(player: Player)
	local bag = bagOf(player)
	local set = outfitOf(player)
	local data = { version = 1, inventory = {}, outfits = {} }
	for _, socket in ipairs(GirlGear.SOCKETS) do
		local list = {}
		for _, item in ipairs(bag[socket] or {}) do
			local raw = itemSnapshot(item)
			if raw then
				table.insert(list, raw)
			end
		end
		data.inventory[socket] = list
	end
	for girlId, equipped in pairs(set) do
		local sockets = {}
		for _, socket in ipairs(GirlGear.SOCKETS) do
			local raw = itemSnapshot(equipped[socket])
			if raw then
				sockets[socket] = raw
			end
		end
		data.outfits[girlId] = sockets
	end
	return data
end

local function restoreGear(player: Player, saved)
	local bag = bagOf(player)
	local set = outfitOf(player)
	for _, socket in ipairs(GirlGear.SOCKETS) do
		bag[socket] = {}
	end
	for girlId in pairs(set) do
		set[girlId] = {}
	end
	if type(saved) ~= "table" then
		return
	end
	if type(saved.inventory) == "table" then
		for _, socket in ipairs(GirlGear.SOCKETS) do
			local list = saved.inventory[socket]
			if type(list) == "table" then
				for _, raw in ipairs(list) do
					local item = itemFromSnapshot(raw)
					if item and item.socket == socket then
						table.insert(bag[socket], item)
					end
				end
			end
		end
	end
	if type(saved.outfits) == "table" then
		for girlId, sockets in pairs(saved.outfits) do
			if type(sockets) == "table" and GIRL_SOCKETS[girlId] then
				local equipped = {}
				for _, socket in ipairs(GIRL_SOCKETS[girlId]) do
					local item = itemFromSnapshot(sockets[socket])
					if item and item.socket == socket then
						local mult = (GIRL_BONUS[girlId] or {})[socket] or 0.5
						equipped[socket] = {
							socket = item.socket,
							grade = item.grade,
							value = item.value,
							effective = math.max(1, math.floor(item.value * mult)),
							stat = item.stat,
							label = item.label,
							colour = item.colour,
							half = mult < 1,
						}
					end
				end
				set[girlId] = equipped
			end
		end
	end
end

local function saveGear(player: Player)
	local Save = SaveModule()
	if not Save or type(Save.profile) ~= "function" then
		return
	end
	local ok, profile = pcall(Save.profile, player)
	if not ok or type(profile) ~= "table" then
		return
	end
	profile.gear = gearSnapshot(player)
	if type(Save.save) == "function" then
		pcall(Save.save, player)
	end
end

local function loadGear(player: Player)
	local Save = SaveModule()
	if not Save or type(Save.profile) ~= "function" then
		return
	end
	local ok, profile = pcall(Save.profile, player)
	if not ok or type(profile) ~= "table" then
		return
	end
	if type(profile.gear) == "table" then
		restoreGear(player, profile.gear)
	else
		profile.gear = gearSnapshot(player)
	end
end

local function push(player: Player, item)
	table.insert(bagOf(player)[item.socket], item)
	saveGear(player)
	print(string.format("[Gear] %s found a %s, +%d %s", player.Name, item.label, item.value, item.stat))
end

-- a seam drops a tool part; a deeper tier drops a better grade
function GirlGear.dropFromSeam(player: Player, tier: string)
	local rank = ({ timber = 1, village = 1, dark = 2, vault = 3 })[tier] or 1
	local grade = if rank >= 3 then (math.random() < 0.35 and "S" or "A") elseif rank == 2 then "B" else "C"
	if math.random() > 0.5 then
		return nil
	end
	local item = makeItem("hands", grade, "seam")
	push(player, item)
	return item
end

-- Marlow's rush core bank drops a charm
function GirlGear.dropFromBank(player: Player, tier: string)
	local grade = if tier == "vault" then "S" elseif tier == "dark" then "A" else "B"
	local item = makeItem("charm", grade, "bank")
	push(player, item)
	return item
end

-- a creature drops a helmet; the vault crab and the worm drop the better ones
function GirlGear.dropFromCreature(player: Player, kind: string)
	local grade = if kind == "worm" or kind == "crab" then "B" else "C"
	if math.random() > 0.6 then
		grade = if grade == "B" then "A" else "B"
	end
	local item = makeItem("head", grade, "creature")
	push(player, item)
	return item
end

-- ---------------------------------------------------------------- the look
local function girlModel(girlId: string): Model?
	local folder = workspace:FindFirstChild("DeepWellGirls")
	if not folder then
		return nil
	end
	local model = folder:FindFirstChild("Girl_" .. girlId)
	if model and model:IsA("Model") then
		return model
	end
	return nil
end

local function clearLook(model: Model)
	local gone = {}
	for _, d in ipairs(model:GetDescendants()) do
		if d:IsA("BasePart") and d.Name:sub(1, 5) == "Gear_" then
			table.insert(gone, d)
		end
	end
	for _, d in ipairs(gone) do
		d:Destroy()
	end
end

local function weldTo(parent: Instance, target: BasePart, name: string, size: Vector3, offset: CFrame,
	colour: Color3, material: Enum.Material, shape: Enum.PartType?): Part
	local p = Instance.new("Part")
	p.Name = name
	p.Size = size
	p.Color = colour
	p.Material = material
	p.Anchored = false
	p.CanCollide = false
	p.CanQuery = false
	p.CanTouch = false
	p.CastShadow = false
	p.Massless = true
	p.TopSurface = Enum.SurfaceType.Smooth
	p.BottomSurface = Enum.SurfaceType.Smooth
	if shape then
		p.Shape = shape
	end
	p.CFrame = target.CFrame * offset
	p.Parent = parent
	local joint = Instance.new("WeldConstraint")
	joint.Part0 = target
	joint.Part1 = p
	joint.Parent = p
	return p
end

-- one real part per socket, in the grade colour, so the gear is visible on the body
local function dress(model: Model, equipped)
	local head = model:FindFirstChild("Head")
	local torso = model:FindFirstChild("UpperTorso")
	local hand = model:FindFirstChild("RightHand")

	if equipped.head and head and head:IsA("BasePart") then
		local item = equipped.head
		local c = item.colour
		local neo = if item.grade == "S" or item.grade == "SS" then Enum.Material.Neon else Enum.Material.Metal
		weldTo(model, head, "Gear_helmet", Vector3.new(1.46, 0.62, 1.4), CFrame.new(0, 0.58, 0), c, neo)
		weldTo(model, head, "Gear_helm_brim", Vector3.new(1.62, 0.16, 0.72), CFrame.new(0, 0.36, -0.72), c, neo)
		weldTo(model, head, "Gear_helm_crest", Vector3.new(0.22, 0.34, 1.0), CFrame.new(0, 0.92, 0), Color3.fromRGB(255, 255, 255), Enum.Material.Neon)
	end

	if equipped.hands and hand and hand:IsA("BasePart") then
		local item = equipped.hands
		local c = item.colour
		local neo = if item.grade == "S" or item.grade == "SS" then Enum.Material.Neon else Enum.Material.Metal
		weldTo(model, hand, "Gear_tool_handle", Vector3.new(0.2, 2.3, 0.2), CFrame.new(0, -0.85, -0.2) * CFrame.Angles(math.rad(-20), 0, 0),
			Color3.fromRGB(120, 92, 64), Enum.Material.Wood)
		weldTo(model, hand, "Gear_tool_head", Vector3.new(1.05, 0.46, 0.54), CFrame.new(0, -1.95, -0.62) * CFrame.Angles(math.rad(-20), 0, 0), c, neo)
		weldTo(model, hand, "Gear_tool_band", Vector3.new(0.32, 0.26, 0.32), CFrame.new(0, -0.22, -0.12), c, neo)
	end

	if equipped.charm and torso and torso:IsA("BasePart") then
		local item = equipped.charm
		local c = item.colour
		weldTo(model, torso, "Gear_charm_cord", Vector3.new(0.06, 0.7, 0.06), CFrame.new(0, -0.1, -0.66) * CFrame.Angles(0, 0, math.rad(6)),
			Color3.fromRGB(70, 62, 54), Enum.Material.SmoothPlastic)
		local gem = weldTo(model, torso, "Gear_charm", Vector3.new(0.55, 0.62, 0.3), CFrame.new(0, -0.5, -0.72), c, Enum.Material.Neon,
			Enum.PartType.Ball)
		local light = Instance.new("PointLight")
		light.Color = c
		light.Range = 4
		light.Brightness = 0.4
		light.Parent = gem
	end
end

-- the health and the charge live on the girl model, so a passer by and the panel read one number
local function applyStats(girlId: string, equipped)
	local model = girlModel(girlId)
	if not model then
		return nil
	end
	local head = (equipped.head and equipped.head.effective) or 0
	local charm = (equipped.charm and equipped.charm.effective) or 0
	local health = GirlGear.BASE_HEALTH + head
	local charge = GirlGear.BASE_CHARGE + charm
	local humanoid = model:FindFirstChildOfClass("Humanoid")
	if humanoid then
		humanoid.MaxHealth = math.max(1, health)
		humanoid.Health = math.max(1, health)
	end
	model:SetAttribute("GirlHP", health)
	model:SetAttribute("GirlChargeMax", charge)
	model:SetAttribute("GirlGearHead", equipped.head and equipped.head.label or "")
	model:SetAttribute("GirlGearHands", equipped.hands and equipped.hands.label or "")
	model:SetAttribute("GirlGearCharm", equipped.charm and equipped.charm.label or "")
	return health, charge
end

function GirlGear.dressAll(player: Player)
	local set = outfitOf(player)
	for girlId, equipped in pairs(set) do
		local signature = table.concat({
			equipped.head and equipped.head.label or "-",
			equipped.hands and equipped.hands.label or "-",
			equipped.charm and equipped.charm.label or "-",
		}, "|")
		if lastLook[girlId] ~= signature then
			local model = girlModel(girlId)
			if model then
				clearLook(model)
				dress(model, equipped)
				applyStats(girlId, equipped)
				lastLook[girlId] = signature
				print(string.format("[Gear] %s's gear is on %s: %s", player.Name, string.upper(girlId), signature))
			end
		end
	end
end

-- ---------------------------------------------------------------- the numbers
-- Shards per hit on a timber seam is 10 a seam over 4 hits: the tool adds to that
function GirlGear.dustOnHit(player: Player): number
	local set = outfitOf(player)
	local equipped = set.miner
	if not equipped or not equipped.hands then
		return 0
	end
	return equipped.hands.effective or 0
end

function GirlGear.dustPerHit(perSeam: number, hits: number): number
	return (perSeam or 0) / math.max(1, hits or 1)
end

function GirlGear.health(player: Player, girlId: string): number
	local equipped = outfitOf(player)[girlId] or {}
	return GirlGear.BASE_HEALTH + ((equipped.head and equipped.head.effective) or 0)
end

function GirlGear.charge(player: Player, girlId: string): number
	local equipped = outfitOf(player)[girlId] or {}
	return GirlGear.BASE_CHARGE + ((equipped.charm and equipped.charm.effective) or 0)
end

-- ---------------------------------------------------------------- equip, refuse, clear
local function bestIn(player: Player, socket: string)
	local list = bagOf(player)[socket] or {}
	local best = nil
	for _, item in ipairs(list) do
		if not best or item.value > best.value then
			best = item
		end
	end
	return best
end

-- the item must match the socket: a helmet will not go in the hands socket
local function fit(player: Player, girlId: string, socket: string): (boolean, string)
	if not GirlGear.VALUE[socket] then
		return false, string.format("No such socket: %s.", tostring(socket))
	end
	local girl = girlById(girlId)
	local name = girl and girl.name or string.upper(girlId)
	local bag = bagOf(player)
	local item = bestIn(player, socket)
	if not item then
		-- plain refusal: what she is carrying does not fit that socket
		for _, other in ipairs(GirlGear.SOCKETS) do
			if other ~= socket and #bag[other] > 0 then
				local line = string.format("%s's %s socket takes a %s. A %s will not fit.", name,
					GirlGear.PART_NAME[socket], GirlGear.PART_NAME[socket], GirlGear.PART_NAME[other])
				print(string.format("[Gear] refused: %s", line))
				return false, line
			end
		end
		return false, string.format("No %s found yet for %s.", GirlGear.PART_NAME[socket], name)
	end
	local mult = (GIRL_BONUS[girlId] or {})[socket] or 0.5
	local fitted = {
		socket = item.socket,
		grade = item.grade,
		value = item.value,
		effective = math.max(1, math.floor(item.value * mult)),
		stat = item.stat,
		label = item.label,
		colour = item.colour,
		half = mult < 1,
	}
	local before = outfitOf(player)[girlId] or {}
	outfitOf(player)[girlId] = before
	before[socket] = fitted
	if mult < 1 then
		return true, string.format("%s fitted a %s at half power: that is %s's trade", name, item.label,
			string.upper(GIRL_TRADE[girlId] == "hands" and "miner" or "fighter") == "MINER" and "Mica Vale" or "Pippa Posy")
	end
	return true, string.format("%s fitted a %s", name, item.label)
end

function GirlGear.equip(player: Player, girlId: string, socket: string)
	local ok, line = fit(player, girlId, socket)
	if not ok then
		return false, line
	end
	local equipped = outfitOf(player)[girlId]
	GirlGear.dressAll(player)
	local girl = girlById(girlId)
	local model = girlModel(girlId)
	if socket == "hands" then
		local base = GirlGear.dustPerHit(10, 4)
		print(string.format("[Gear] %s hands %s fitted on %s: Shards per hit %.1f -> %.1f (a 4 hit timber seam: 10 -> %d Shards)",
			player.Name, equipped.hands.grade, girl and girl.name or girlId, base, base + (equipped.hands.effective or 0),
			10 + (equipped.hands.effective or 0) * 4))
	end
	if socket == "head" then
		local hp = GirlGear.health(player, girlId)
		print(string.format("[Gear] %s head %s fitted on %s: health %d -> %d", player.Name, equipped.head.grade,
			girl and girl.name or girlId, GirlGear.BASE_HEALTH, hp))
	end
	if socket == "charm" then
		local charge = GirlGear.charge(player, girlId)
		print(string.format("[Gear] %s charm %s fitted on %s: ability charge %d -> %d", player.Name, equipped.charm.grade,
			girl and girl.name or girlId, GirlGear.BASE_CHARGE, charge))
	end
	_ = model
	saveGear(player)
	return true, line
end

function GirlGear.equipBest(player: Player, girlId: string)
	local fitted, refused = {}, {}
	for _, socket in ipairs(GIRL_SOCKETS[girlId] or {}) do
		local ok, line = fit(player, girlId, socket)
		if ok then
			table.insert(fitted, line)
		else
			table.insert(refused, line)
		end
	end
	if #fitted == 0 then
		return false, refused[1] or "Nothing to fit yet."
	end
	GirlGear.dressAll(player)
	local girl = girlById(girlId)
	local equipped = outfitOf(player)[girlId]
	local bits = {}
	for _, socket in ipairs(GIRL_SOCKETS[girlId] or {}) do
		if equipped[socket] then
			table.insert(bits, string.format("%s +%d %s", GirlGear.PART_NAME[socket], equipped[socket].value, equipped[socket].stat))
		end
	end
	saveGear(player)
	print(string.format("[Gear] %s fitted the best gear on %s: %s", player.Name, girl and girl.name or girlId,
		table.concat(bits, ", ")))
	return true, table.concat(bits, ", ")
end

function GirlGear.clear(player: Player, girlId: string)
	outfitOf(player)[girlId] = {}
	GirlGear.dressAll(player)
	local model = girlModel(girlId)
	if model then
		clearLook(model)
	end
	applyStats(girlId, {})
	saveGear(player)
	local girl = girlById(girlId)
	print(string.format("[Gear] %s took every item off %s", player.Name, girl and girl.name or girlId))
	return true, "Every item off."
end

-- ---------------------------------------------------------------- the panel state
function GirlGear.state(player: Player)
	local DeepWell = Deep()
	local girls = {}
	local set = outfitOf(player)
	local bag = bagOf(player)
	for _, girl in ipairs((DeepWell and DeepWell.GIRLS) or {}) do
		local equipped = set[girl.id] or {}
		local sockets = {}
		for _, socket in ipairs(GIRL_SOCKETS[girl.id] or {}) do
			local item = equipped[socket]
			local carried = 0
			for _, held in ipairs(bag[socket]) do
				carried += 1
				_ = held
			end
			table.insert(sockets, {
				id = socket,
				part = GirlGear.PART_NAME[socket],
				stat = GirlGear.STAT[socket],
				grade = item and item.grade or "",
				label = item and item.label or "empty",
				value = item and (item.effective or item.value) or 0,
				half = item and item.half or false,
				colour = item and item.colour or Color3.fromRGB(70, 68, 80),
				carried = carried,
			})
		end
		table.insert(girls, {
			id = girl.id,
			name = girl.name,
			role = girl.role,
			accent = girl.accent,
			sockets = sockets,
			health = GirlGear.health(player, girl.id),
			charge = GirlGear.charge(player, girl.id),
			dustPerHit = GirlGear.dustOnHit(player),
		})
	end
	return { girls = girls }
end

-- ---------------------------------------------------------------- start
local started = false

function GirlGear.start()
	if started then
		return
	end
	started = true
	local remotes = ReplicatedStorage:FindFirstChild("GearRemotes")
	if remotes then
		remotes:Destroy()
	end
	remotes = Instance.new("Folder")
	remotes.Name = "GearRemotes"
	remotes.Parent = ReplicatedStorage

	local state = Instance.new("RemoteFunction")
	state.Name = "State"
	state.Parent = remotes
	state.OnServerInvoke = function(player)
		return GirlGear.state(player)
	end

	local equip = Instance.new("RemoteFunction")
	equip.Name = "Equip"
	equip.Parent = remotes
	equip.OnServerInvoke = function(player, girlId, socket)
		local ok, line = GirlGear.equip(player, tostring(girlId), tostring(socket))
		local s = GirlGear.state(player)
		s.ok = ok
		s.line = line
		return s
	end

	local best = Instance.new("RemoteFunction")
	best.Name = "Best"
	best.Parent = remotes
	best.OnServerInvoke = function(player, girlId)
		local ok, line = GirlGear.equipBest(player, tostring(girlId))
		local s = GirlGear.state(player)
		s.ok = ok
		s.line = line
		return s
	end

	local clear = Instance.new("RemoteFunction")
	clear.Name = "Clear"
	clear.Parent = remotes
	clear.OnServerInvoke = function(player, girlId)
		local ok, line = GirlGear.clear(player, tostring(girlId))
		local s = GirlGear.state(player)
		s.ok = ok
		s.line = line
		return s
	end

	Players.PlayerAdded:Connect(function(player)
		bagOf(player)
		outfitOf(player)
		loadGear(player)
		GirlGear.dressAll(player)
	end)
	Players.PlayerRemoving:Connect(function(player)
		saveGear(player)
		inventory[player] = nil
		outfits[player] = nil
	end)
	for _, player in ipairs(Players:GetPlayers()) do
		bagOf(player)
		outfitOf(player)
		loadGear(player)
		GirlGear.dressAll(player)
	end

	-- a small hook so a Studio session can drive the real gear
	local store = game:GetService("ServerStorage")
	local old = store:FindFirstChild("GearControl")
	if old then
		old:Destroy()
	end
	local control = Instance.new("Folder")
	control.Name = "GearControl"
	local function hook(name: string, fn)
		local fnObj = Instance.new("BindableFunction")
		fnObj.Name = name
		fnObj.OnInvoke = fn
		fnObj.Parent = control
	end
	hook("Grant", function(socket, grade, source)
		local player = Players:GetPlayers()[1]
		if not player then
			return "no player"
		end
		local item = makeItem(tostring(socket), tostring(grade), tostring(source or "seam"))
		push(player, item)
		return item.label
	end)
	hook("Equip", function(girlId, socket)
		local player = Players:GetPlayers()[1]
		if not player then
			return "no player"
		end
		local ok, line = GirlGear.equip(player, tostring(girlId), tostring(socket))
		return tostring(ok) .. " " .. tostring(line)
	end)
	hook("Best", function(girlId)
		local player = Players:GetPlayers()[1]
		if not player then
			return "no player"
		end
		local ok, line = GirlGear.equipBest(player, tostring(girlId))
		return tostring(ok) .. " " .. tostring(line)
	end)
	hook("Clear", function(girlId)
		local player = Players:GetPlayers()[1]
		if not player then
			return "no player"
		end
		GirlGear.clear(player, tostring(girlId))
		return "cleared"
	end)
	hook("State", function()
		local player = Players:GetPlayers()[1]
		if not player then
			return "no player"
		end
		local s = GirlGear.state(player)
		local bits = {}
		for _, girl in ipairs(s.girls) do
			local sockets = {}
			for _, socket in ipairs(girl.sockets) do
				table.insert(sockets, string.format("%s=%s", socket.part, socket.label))
			end
			table.insert(bits, string.format("%s[%s] hp %d charge %d", girl.name, table.concat(sockets, ","), girl.health, girl.charge))
		end
		return table.concat(bits, " | ")
	end)
	hook("Look", function(girlId)
		local model = girlModel(tostring(girlId))
		if not model then
			return "no model"
		end
		local bits = {}
		for _, d in ipairs(model:GetDescendants()) do
			if d:IsA("BasePart") and d.Name:sub(1, 5) == "Gear_" then
				table.insert(bits, d.Name)
			end
		end
		return table.concat(bits, ",")
	end)
	control.Parent = store

	print(string.format("[Gear] three sockets, five grades; Mica Vale takes hands, Pippa Posy takes head, both take a charm"))
end

return GirlGear
