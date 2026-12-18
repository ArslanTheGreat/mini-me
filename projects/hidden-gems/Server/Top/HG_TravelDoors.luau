--!nonstrict
-- ServerScriptService/BetaServer/TravelDoors  (also runs as a Script in the two map places)
-- Pass 120: the doors now point at the two live copies inside BETA's universe, so a real jump is possible.
--   Wellmouth       102583151469622  (BETA, the village)
--   Hollow Lanterns 107283362385679
--   Lost Meridian   86033568702773
-- Every id comes from ReplicatedStorage.Shared.Config.Warp.Places. The two old map ids are separate
-- experiences now, are not in that table, and are never used.
--
-- In BETA the pair stands east of the quest board. In each map the pair stands either side of the path
-- between the spawn and the return gate, facing the player who walks up from the spawn.
--
-- A prompt on a door saves the player first, then calls TeleportAsync with TeleportOptions. A refusal is
-- retried up to the docs' five attempts, then the player is told the plain truth. See
-- docs/ROBLOX-PLACE-LINKING.md.

local Players = game:GetService("Players")
local TeleportService = game:GetService("TeleportService")

local Shared = game:GetService("ReplicatedStorage"):WaitForChild("Shared")
local Config = require(Shared:WaitForChild("Config"))

-- BETA has the Save module next to this file. A map place does not, so the save step is skipped there and
-- the log says so; the doors still work.
local Save = nil
do
	local folder = game.ServerScriptService:FindFirstChild("BetaServer")
	if folder then
		local ok, mod = pcall(function()
			return require(folder:WaitForChild("Save", 5))
		end)
		if ok then
			Save = mod
		end
	end
end
local Doors = {}

local Warp = Config.Warp
local Places = Warp.Places

-- Pass 20 round 17: a NaN or non-positive cooldown would allow spam or block travel forever.
local function cooldownSeconds(value)
	if type(value) ~= "number" and type(value) ~= "string" then
		return 8
	end
	local n = tonumber(value)
	if n == nil or n ~= n or n == math.huge or n == -math.huge or n <= 0 then
		return 8
	end
	return n
end

local Cfg = {
	-- Where the pair stands in each place. `here` is the ground point under the middle of the frame;
	-- `yaw` turns the frame so its face looks at the player who walks up.
	byPlace = {
		[Places.Wellmouth] = {
			yaw = 90, -- faces west, into the plaza
			doors = {
				{ key = "HollowLanterns", name = "HOLLOW LANTERNS", here = Vector3.new(4022, 0.6, 802) },
				{ key = "LostMeridian", name = "LOST MERIDIAN", here = Vector3.new(4022, 0.6, 816) },
			},
		},
		[Places.HollowLanterns] = {
			yaw = 0, -- faces south, at the player who walks up from the spawn
			doors = {
				{ key = "Wellmouth", name = "WELLMOUTH", here = Vector3.new(-7, 1.9, 4) },
				{ key = "LostMeridian", name = "LOST MERIDIAN", here = Vector3.new(7, 1.9, 4) },
			},
		},
		[Places.LostMeridian] = {
			yaw = 0,
			doors = {
				{ key = "Wellmouth", name = "WELLMOUTH", here = Vector3.new(-7, 1.1, 4) },
				{ key = "HollowLanterns", name = "HOLLOW LANTERNS", here = Vector3.new(7, 1.1, 4) },
			},
		},
	},

	width = 8, -- studs across the frame
	height = 9, -- studs from the ground to the top of the lintel
	post = 1.2,
	panelHeight = 7,
	lintel = 1.2,
	gemSize = 0.7,

	code = {
		stone = Color3.fromRGB(158, 140, 116),
		stoneDark = Color3.fromRGB(132, 130, 124),
		timber = Color3.fromRGB(126, 94, 64),
		timberDark = Color3.fromRGB(96, 70, 48),
		gem = Color3.fromRGB(255, 196, 120),
		text = Color3.fromRGB(240, 226, 200),
	},

	prompt = {
		action = "Travel",
		distance = 12,
		hold = 0,
	},

	cooldown = cooldownSeconds(Warp.CooldownSeconds),
	attempts = 5, -- the docs' cap
	retryDelay = 1,
	floodDelay = 15,
	settleDelay = 6,

	message = "Travel interrupted. Try again in a moment.",

	folder = "HG_TravelDoors",
}

local lastTry = {}
local busy = {}

-- ---------------------------------------------------------------- the build
local function corral(parent: Instance, name: string, size: Vector3, at: Vector3, colour: Color3, material: Enum.Material)
	local p = Instance.new("Part")
	p.Name = name
	p.Anchored = true
	p.Size = size
	p.Position = at
	p.Color = colour
	p.Material = material
	p.TopSurface = Enum.SurfaceType.Smooth
	p.BottomSurface = Enum.SurfaceType.Smooth
	p.Parent = parent
	return p
end

local function groundAt(x: number, z: number, fallback: number): number
	local ray = RaycastParams.new()
	ray.FilterType = Enum.RaycastFilterType.Exclude
	ray.FilterDescendantsInstances = { workspace:FindFirstChild(Cfg.folder) }
	-- Pass 20 round 16: only solid, non-water ground may plant a travel door.
	ray.RespectCanCollide = true
	ray.IgnoreWater = true
	local hit = workspace:Raycast(Vector3.new(x, fallback + 40, z), Vector3.new(0, -80, 0), ray)
	if hit then
		return hit.Position.Y
	end
	return fallback
end

local function buildDoor(holder: Instance, door, index: number, yaw: number)
	local existing = holder:FindFirstChild("Door_" .. door.key)
	if existing then
		local prompt = existing:FindFirstChild("TravelPrompt", true)
		if not (prompt and prompt:IsA("ProximityPrompt")) then
			if prompt then prompt:Destroy() end
			local host = existing:FindFirstChild("Handle", true) or existing:FindFirstChild("Panel", true) or existing:FindFirstChild("Sill", true)
			if host and host:IsA("BasePart") then
				local freshPrompt = Instance.new("ProximityPrompt")
				freshPrompt.Name = "TravelPrompt"
				freshPrompt.ObjectText = door.name
				freshPrompt.ActionText = Cfg.prompt.action
				freshPrompt.MaxActivationDistance = Cfg.prompt.distance
				freshPrompt.HoldDuration = Cfg.prompt.hold
				freshPrompt.RequiresLineOfSight = false
				freshPrompt.Enabled = Places[door.key] ~= nil and Places[door.key] ~= game.PlaceId
				freshPrompt.Parent = host
			end
		end
		return existing, false -- never delete: a second call reuses what is already standing
	end

	local model = Instance.new("Model")
	model.Name = "Door_" .. door.key
	model:SetAttribute("TravelPlaceId", Places[door.key])
	model:SetAttribute("TravelName", door.name)
	model:SetAttribute("TravelIndex", index)
	model.Parent = holder

	local w, h = Cfg.width, Cfg.height
	local post = Cfg.post
	-- Built in local space: width along x, the face looks down -z, the ground at y 0. The whole model is
	-- then turned by `yaw` and moved onto the ground, so no part floats.
	local sill = corral(model, "Sill", Vector3.new(w, 0.4, post * 1.6), Vector3.new(0, 0.2, 0),
		Cfg.code.stoneDark, Enum.Material.Slate)
	sill:SetAttribute("TravelDoorPart", true)

	for _, side in ipairs({ -1, 1 }) do
		local postPart = corral(model, "Post" .. (if side < 0 then "Left" else "Right"),
			Vector3.new(post, h - Cfg.lintel, post),
			Vector3.new(side * (w / 2 - post / 2), 0.4 + (h - Cfg.lintel) / 2, 0),
			Cfg.code.stone, Enum.Material.Slate)
		postPart:SetAttribute("TravelDoorPart", true)
	end

	corral(model, "Lintel", Vector3.new(w, Cfg.lintel, post),
		Vector3.new(0, h - Cfg.lintel / 2, 0), Cfg.code.stone, Enum.Material.Slate)

	local panelBottom = 0.4
	local panel = corral(model, "Panel", Vector3.new(w - post * 2, Cfg.panelHeight, 0.4),
		Vector3.new(0, panelBottom + Cfg.panelHeight / 2, 0.15),
		Cfg.code.timberDark, Enum.Material.WoodPlanks)
	panel:SetAttribute("TravelDoorPart", true)

	for _, side in ipairs({ -1, 1 }) do
		local brace = corral(model, "Brace", Vector3.new(0.35, Cfg.panelHeight - 0.6, 0.18),
			Vector3.new(side * (w / 4), panelBottom + Cfg.panelHeight / 2, -0.06),
			Cfg.code.timber, Enum.Material.Wood)
		brace.CanCollide = false
		brace.CanQuery = false
	end

	-- the sign over the door: a timber plate on the lintel face, with the name cut into it
	local sign = corral(model, "Sign", Vector3.new(w - 2.2, 1.1, 0.25),
		Vector3.new(0, h - Cfg.lintel / 2, -0.62), Cfg.code.timber, Enum.Material.WoodPlanks)
	sign.CanCollide = false
	sign.CanQuery = false
	local face = Instance.new("SurfaceGui")
	face.Name = "SignFace"
	face.Face = Enum.NormalId.Front
	face.CanvasSize = Vector2.new(500, 100)
	face.LightInfluence = 0
	face.Parent = sign
	local label = Instance.new("TextLabel")
	label.Name = "Name"
	label.BackgroundTransparency = 1
	label.Size = UDim2.fromScale(1, 1)
	label.Font = Enum.Font.GothamBold
	label.TextScaled = true
	label.TextColor3 = Cfg.code.text
	label.Text = door.name
	label.Parent = face

	-- one lit gem on the lintel, so both doors read at night
	local gem = Instance.new("Part")
	gem.Name = "Gem"
	gem.Shape = Enum.PartType.Ball
	gem.Anchored = true
	gem.Size = Vector3.new(Cfg.gemSize, Cfg.gemSize, Cfg.gemSize)
	gem.Position = Vector3.new(0, h + Cfg.gemSize / 2, 0)
	gem.Color = Cfg.code.gem
	gem.Material = Enum.Material.Neon
	gem.CanCollide = false
	gem.CanQuery = false
	gem.CanTouch = false
	gem.Parent = model
	local lamp = Instance.new("PointLight")
	lamp.Brightness = 1.15
	lamp.Range = 20
	lamp.Color = Cfg.code.gem
	lamp.Shadows = false
	lamp.Parent = gem

	-- the handle, in front of the panel. The prompt hangs on it: a prompt on the panel itself is drawn
	-- inside the door and the panel hides it, which was measured in Play.
	local handle = corral(model, "Handle", Vector3.new(0.5, 0.5, 0.3),
		Vector3.new(0, panelBottom + 3.6, -0.25), Cfg.code.timber, Enum.Material.Wood)
	handle.CanCollide = false
	handle.CanQuery = false

	local prompt = Instance.new("ProximityPrompt")
	prompt.Name = "TravelPrompt"
	prompt.ObjectText = door.name
	prompt.ActionText = Cfg.prompt.action
	prompt.MaxActivationDistance = Cfg.prompt.distance
	prompt.HoldDuration = Cfg.prompt.hold
	prompt.RequiresLineOfSight = false
	prompt.Enabled = Places[door.key] ~= nil and Places[door.key] ~= game.PlaceId
	prompt.Parent = handle

	-- put the frame on the ground and turn it to face the walker
	local ground = groundAt(door.here.X, door.here.Z, door.here.Y)
	model.PrimaryPart = sill
	model:PivotTo(CFrame.new(Vector3.new(door.here.X, ground + sill.Size.Y/2, door.here.Z)) * CFrame.Angles(0, math.rad(yaw), 0))
	model:SetAttribute("TravelGroundY", ground)

	return model, true
end

-- ---------------------------------------------------------------- the jump
local function say(player: Player, text: string)
	if Save then
		pcall(function()
			Save.toast(player, text)
		end)
	end
	player:SetAttribute("BETA_TravelNote", text)
	player:SetAttribute("BETA_TravelAt", os.clock())
end

local function optionsFor(door): TeleportOptions
	local options = Instance.new("TeleportOptions")
	-- Only an id and a name: teleport data is visible to the client, and the docs say keep it non-secure.
	options:SetTeleportData({ from = game.PlaceId, door = door.key })
	return options
end

-- All entrances share a single pending trip per player. Ignore timers from previous attempts.
local function finish(player, trip, text)
	if busy[player] ~= trip then return end
	busy[player] = nil
	player:SetAttribute("BETA_TravelState", "refused")
	say(player, text)
end

local attempt
local function retry(player, trip, serial, delaySeconds)
	if trip.waiting then return end
	if busy[player] ~= trip or trip.serial ~= serial then return end
	trip.serial += 1
	if trip.tries >= Cfg.attempts then
		finish(player, trip, Cfg.message)
		return
	end
	say(player, "Route busy. Trying again…")
	trip.waiting = true
	task.delay(delaySeconds, attempt, player, trip)
end

attempt = function(player, trip)
	if busy[player] ~= trip or player.Parent ~= Players then return end
	trip.waiting = false
	trip.tries += 1
	trip.serial += 1
	local serial = trip.serial
	local opts = optionsFor(trip.door)
	local ok, err = pcall(function()
		TeleportService:TeleportAsync(trip.id, { player }, opts)
	end)
	if busy[player] ~= trip or trip.serial ~= serial then return end
	if not ok then
		warn("[TravelDoors]", err)
		retry(player, trip, serial, Cfg.retryDelay)
		return
	end
	player:SetAttribute("BETA_TravelState", "asked")
	task.delay(Cfg.settleDelay, function()
		if player.Parent == Players and trip.serial == serial then finish(player, trip, Cfg.message) end
	end)
end

local function travel(player, door)
	local id = Places[door.key]
	if not id or id==game.PlaceId or busy[player] then return end
	local now = os.clock()
	if lastTry[player] and now - lastTry[player] < Cfg.cooldown then return end
	if type(Config.canWarp)=="function" then
		local ok, reason = pcall(Config.canWarp, player)
		if not ok then say(player,Cfg.message) return end
		if type(reason)=="string" and reason~="" then say(player,reason) return end
	end
	lastTry[player] = now
	local trip = {id=id, door=door, serial=0, tries=0}
	busy[player] = trip
	player:SetAttribute("BETA_TravelState","trying")
	if Save then
		local ok, saved = pcall(function() return Save.save(player) end)
		print(string.format("[TravelDoors] save before travel for %s: ok=%s saved=%s", player.Name, tostring(ok), tostring(saved)))
		if not ok or not saved then
			finish(player, trip, "Could not save. Travel paused.")
			return
		end
	end
	attempt(player, trip)
end

local function bindPads()
	local link = workspace:FindFirstChild("HG_Beta_Link")
	local entrance = link and link:FindFirstChild("ReturnPad")
	local back = entrance and entrance:FindFirstChild("ReturnPrompt")
	if back and not back:IsA("ProximityPrompt") then
		back = nil
	end
	if back then
		back.Triggered:Connect(function(player) travel(player,{key="Wellmouth"}) end)
		link:SetAttribute("ReturnReady",true)
	end
	local names = { Wellmouth="Wellmouth", HollowLanterns="Hollow Lanterns", LostMeridian="Lost Meridian" }
	for _,pad in ipairs(workspace:GetDescendants()) do
		if not pad:IsA("BasePart") or not pad.Name:match("^HG_Warp_") then continue end
		local key = pad:GetAttribute("WarpTo")
		if type(key) ~= "string" then continue end
		local prompt = pad:FindFirstChild("WarpPrompt")
		if prompt and not prompt:IsA("ProximityPrompt") then
			prompt:Destroy()
			prompt = nil
		end
		if not prompt then
			prompt = Instance.new("ProximityPrompt")
		end
		prompt.Name="WarpPrompt"
		prompt.ActionText=Cfg.prompt.action
		prompt.ObjectText=names[key] or key
		prompt.HoldDuration=1
		prompt.MaxActivationDistance=10
		prompt.RequiresLineOfSight=false
		local entrancePart = if entrance and entrance:IsA("BasePart") then entrance else nil
		local duplicate = back and entrancePart and key=="Wellmouth" and (pad.Position-entrancePart.Position).Magnitude < 2
		prompt.Enabled=Places[key]~=nil and Places[key]~=game.PlaceId and not duplicate
		prompt.Parent=pad
		if prompt.Enabled then
			prompt.Triggered:Connect(function(player) travel(player,{key=key}) end)
		end
	end
end

-- ---------------------------------------------------------------- the start
local started = false
function Doors.start()
	if started then return workspace:FindFirstChild(Cfg.folder) end
	started = true
	local layout = Cfg.byPlace[game.PlaceId]
	if not layout then
		print(string.format("[TravelDoors] place %d has no door layout, nothing built", game.PlaceId))
		return nil
	end

	local holder = workspace:FindFirstChild(Cfg.folder)
	if not holder then
		holder = Instance.new("Folder")
		holder.Name = Cfg.folder
		holder.Parent = workspace
	end
	holder:SetAttribute("TravelMessage", Cfg.message)

	local built = 0
	for index, door in ipairs(layout.doors) do
		local model, fresh = buildDoor(holder, door, index, layout.yaw)
		local prompt = model:FindFirstChild("TravelPrompt", true)
		if prompt and not prompt:GetAttribute("TravelWired") then
			prompt:SetAttribute("TravelWired", true)
			prompt.Triggered:Connect(function(player)
				travel(player, door)
			end)
		end
		if fresh then
			built += 1
		end
		print(string.format("[TravelDoors] %s at %s -> place %d", door.name, tostring(door.here), Places[door.key]))
	end

	bindPads()
	TeleportService.TeleportInitFailed:Connect(function(player, result, message, placeId)
		local trip = busy[player]
		if not trip or trip.id ~= placeId or trip.tries == 0 then return end
		player:SetAttribute("BETA_TravelLast", tostring(message))
		if result == Enum.TeleportResult.Flooded or result == Enum.TeleportResult.Failure then
			retry(player, trip, trip.serial, result == Enum.TeleportResult.Flooded and Cfg.floodDelay or Cfg.retryDelay)
		else
			finish(player, trip, Cfg.message)
		end
	end)

	Players.PlayerRemoving:Connect(function(player)
		lastTry[player] = nil
		busy[player] = nil
	end)

	print(string.format("[TravelDoors] place %d: %d door(s) built, %d standing", game.PlaceId, built, #holder:GetChildren()))
	return holder
end

Doors.Config = Cfg

-- In BETA this file is a ModuleScript and VillageCavern starts it. In the two map places it is a Script,
-- so it starts itself.
if script:IsA("Script") then
	task.defer(function()
		local ok, err = pcall(Doors.start)
		if not ok then
			print("[TravelDoors] did not start: " .. tostring(err))
		end
	end)
end

return Doors
