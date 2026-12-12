--!nonstrict
-- ServerScriptService/BetaServer/TravelDoors
-- Pass 119: two doors in the village that prove travel. They stand side by side on the plaza floor east of the
-- quest board, facing the plaza: one for Hollow Lanterns (place 88551879661322), one for Lost Meridian
-- (91217345840369). A prompt on each door saves the player first, then calls TeleportAsync.
--
-- The honest part: both maps are still their own universes, so Roblox refuses the jump. This module follows the
-- docs' retry pattern (TeleportOptions, TeleportInitFailed, five attempts) and tells the player the plain truth
-- instead of pretending. See docs/ROBLOX-PLACE-LINKING.md.
--
-- Every value lives in Config. Nothing here touches the mine, the cards, the girls, the pickaxe or the HUD.

local Players = game:GetService("Players")
local TeleportService = game:GetService("TeleportService")

local Save = require(script.Parent:WaitForChild("Save"))

local Doors = {}

local Config = {
	-- The two places. Place id only: Roblox picks a public server of that place.
	doors = {
		{
			key = "HollowLanterns",
			placeId = 88551879661322,
			name = "HOLLOW LANTERNS",
			-- Ground here is the plaza inlay, top at y 0.60. The pair stands east of the quest board at
			-- (4000, 808), side by side along z with 6 studs of clear floor between them, and faces west
			-- into the plaza, where the player walks up.
			here = Vector3.new(4022, 0.6, 802),
		},
		{
			key = "LostMeridian",
			placeId = 91217345840369,
			name = "LOST MERIDIAN",
			here = Vector3.new(4022, 0.6, 816),
		},
	},
	facing = Vector3.new(-1, 0, 0), -- the doors look this way: west, at the plaza and the quest board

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

	cooldown = 8, -- seconds between tries for one player
	attempts = 5, -- the docs' cap
	retryDelay = 1,
	floodDelay = 15,
	settleDelay = 6, -- how long to wait before calling a silent failure a failure

	message = "This route is not open yet.",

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

local function buildDoor(holder: Instance, door, index: number)
	local existing = holder:FindFirstChild("Door_" .. door.key)
	if existing then
		return existing, false -- never delete: a second call reuses what is already standing
	end

	local model = Instance.new("Model")
	model.Name = "Door_" .. door.key
	model:SetAttribute("TravelPlaceId", door.placeId)
	model:SetAttribute("TravelName", door.name)
	model:SetAttribute("TravelIndex", index)
	model.Parent = holder

	local w, h = Config.width, Config.height
	local post = Config.post
	local ground = door.here
	-- Width runs along z here, so the frame's face looks west at the plaza. Every height is measured from the
	-- ground under the door, so no part floats.
	local front = ground.X - 0.6

	-- the sill the frame stands on, so the posts are never in the air
	corral(model, "Sill", Vector3.new(post * 1.6, 0.4, w), Vector3.new(ground.X, ground.Y + 0.2, ground.Z),
		Config.code.stoneDark, Enum.Material.Slate)

	for _, side in ipairs({ -1, 1 }) do
		local postPart = corral(model, "Post" .. (if side < 0 then "Left" else "Right"),
			Vector3.new(post, h - Config.lintel, post),
			Vector3.new(front, ground.Y + 0.4 + (h - Config.lintel) / 2, ground.Z + side * (w / 2 - post / 2)),
			Config.code.stone, Enum.Material.Slate)
		postPart:SetAttribute("TravelDoorPart", true)
	end

	corral(model, "Lintel", Vector3.new(post, Config.lintel, w),
		Vector3.new(front, ground.Y + h - Config.lintel / 2, ground.Z), Config.code.stone, Enum.Material.Slate)

	local panelBottom = ground.Y + 0.4
	local panel = corral(model, "Panel", Vector3.new(0.4, Config.panelHeight, w - post * 2),
		Vector3.new(front + 0.15, panelBottom + Config.panelHeight / 2, ground.Z),
		Config.code.timberDark, Enum.Material.WoodPlanks)
	panel:SetAttribute("TravelDoorPart", true)

	-- two braces on the panel face, so it reads as timber and not a slab
	for _, side in ipairs({ -1, 1 }) do
		local brace = corral(model, "Brace", Vector3.new(0.18, Config.panelHeight - 0.6, 0.35),
			Vector3.new(front - 0.06, panelBottom + Config.panelHeight / 2, ground.Z + side * (w / 4)),
			Config.code.timber, Enum.Material.Wood)
		brace.CanCollide = false
		brace.CanQuery = false
	end

	-- the sign over the door: a timber plate on the lintel face, with the name cut into it
	local sign = corral(model, "Sign", Vector3.new(0.25, 1.1, w - 2.2),
		Vector3.new(front - 0.62, ground.Y + h - Config.lintel / 2, ground.Z), Config.code.timber, Enum.Material.WoodPlanks)
	sign.CanCollide = false
	sign.CanQuery = false
	local face = Instance.new("SurfaceGui")
	face.Name = "SignFace"
	face.Face = Enum.NormalId.Left
	face.CanvasSize = Vector2.new(500, 100)
	face.LightInfluence = 0
	face.Parent = sign
	local label = Instance.new("TextLabel")
	label.Name = "Name"
	label.BackgroundTransparency = 1
	label.Size = UDim2.fromScale(1, 1)
	label.Font = Enum.Font.GothamBold
	label.TextScaled = true
	label.TextColor3 = Config.code.text
	label.Text = door.name
	label.Parent = face

	-- one lit gem on the lintel, so both doors read at night
	local gem = Instance.new("Part")
	gem.Name = "Gem"
	gem.Shape = Enum.PartType.Ball
	gem.Anchored = true
	gem.Size = Vector3.new(Config.gemSize, Config.gemSize, Config.gemSize)
	gem.Position = Vector3.new(front, ground.Y + h + Config.gemSize / 2, ground.Z)
	gem.Color = Config.code.gem
	gem.Material = Enum.Material.Neon
	gem.CanCollide = false
	gem.CanQuery = false
	gem.CanTouch = false
	gem.Parent = model
	local lamp = Instance.new("PointLight")
	lamp.Brightness = 1.4
	lamp.Range = 20
	lamp.Color = Config.code.gem
	lamp.Shadows = false
	lamp.Parent = gem

	-- the handle, in front of the panel. The prompt hangs on it: a prompt on the panel itself is drawn inside
	-- the door and the panel hides it, which was measured in Play before this part existed.
	local handle = corral(model, "Handle", Vector3.new(0.3, 0.5, 0.5),
		Vector3.new(front - 0.25, panelBottom + 3.6, ground.Z), Config.code.timber, Enum.Material.Wood)
	handle.CanCollide = false
	handle.CanQuery = false

	-- the prompt the player sees: one touch on a phone, one key on a keyboard
	local prompt = Instance.new("ProximityPrompt")
	prompt.Name = "TravelPrompt"
	prompt.ObjectText = door.name
	prompt.ActionText = Config.prompt.action
	prompt.MaxActivationDistance = Config.prompt.distance
	prompt.HoldDuration = Config.prompt.hold
	prompt.RequiresLineOfSight = false
	prompt.Enabled = true
	prompt.Parent = handle

	return model, true
end

-- ---------------------------------------------------------------- the jump
local function refusalOf(err: any): string
	local text = tostring(err)
	text = string.gsub(text, "^.-:%d+:%s*", "") -- strip the file:line prefix the engine puts in front
	return text
end

local function say(player: Player, text: string)
	pcall(function()
		Save.toast(player, text)
	end)
	player:SetAttribute("BETA_TravelNote", text)
	player:SetAttribute("BETA_TravelAt", os.clock())
end

local function optionsFor(door): TeleportOptions
	local options = Instance.new("TeleportOptions")
	-- Only an id and a name: teleport data is visible to the client, and the docs say keep it non-secure.
	options:SetTeleportData({ from = game.PlaceId, door = door.key })
	return options
end

local function finish(player: Player, door, reason: string)
	busy[player] = nil
	player:SetAttribute("BETA_TravelState", "refused")
	player:SetAttribute("BETA_TravelLast", reason)
	print(string.format("[TravelDoors] REFUSED %s -> %s (%d): %s", player.Name, door.name, door.placeId, reason))
	say(player, Config.message)
end

local attempt

local function succeed(player: Player, door)
	player:SetAttribute("BETA_TravelState", "asked")
	print(string.format("[TravelDoors] asked Roblox to move %s to %s (%d)", player.Name, door.name, door.placeId))
	-- The docs say a call can be accepted and still fail without an error. If the player is still here after
	-- the settle delay, treat it as a refusal and say so.
	task.delay(Config.settleDelay, function()
		if player.Parent == Players then
			finish(player, door, "the player is still in this server after the call, so the jump did not happen")
		end
	end)
end

function attempt(player: Player, door, count: number, options: TeleportOptions?)
	if player.Parent ~= Players then
		return
	end
	if count > Config.attempts then
		finish(player, door, string.format("stopped after %d attempts, the docs' cap", Config.attempts))
		return
	end
	local opts = options or optionsFor(door)
	local ok, err = pcall(function()
		return TeleportService:TeleportAsync(door.placeId, { player }, opts)
	end)
	if ok then
		succeed(player, door)
		return
	end
	local reason = refusalOf(err)
	player:SetAttribute("BETA_TravelLast", reason)
	print(string.format("[TravelDoors] attempt %d/%d refused %s -> %s (%d): %s",
		count, Config.attempts, player.Name, door.name, door.placeId, reason))
	task.delay(Config.retryDelay, function()
		attempt(player, door, count + 1, opts)
	end)
end

local function travel(player: Player, door)
	local now = os.clock()
	if lastTry[player] and now - lastTry[player] < Config.cooldown then
		return
	end
	if busy[player] then
		return
	end
	lastTry[player] = now
	busy[player] = door
	player:SetAttribute("BETA_TravelState", "trying")

	-- Save first, then jump. The docs discard all local data at the teleport, so the profile must be written
	-- before the call. Studio may have no DataStore; the save result is logged either way.
	local ok, saved = pcall(function()
		return Save.save(player)
	end)
	print(string.format("[TravelDoors] save before travel for %s: ok=%s saved=%s", player.Name, tostring(ok), tostring(saved)))

	attempt(player, door, 1, nil)
end

-- ---------------------------------------------------------------- the start
function Doors.start()
	local holder = workspace:FindFirstChild(Config.folder)
	if not holder then
		holder = Instance.new("Folder")
		holder.Name = Config.folder
		holder.Parent = workspace
	end
	holder:SetAttribute("TravelMessage", Config.message)

	local built = 0
	for index, door in ipairs(Config.doors) do
		local model, fresh = buildDoor(holder, door, index)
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
		print(string.format("[TravelDoors] %s at %.1f, %.1f, %.1f -> place %d", door.name, door.here.X, door.here.Y, door.here.Z, door.placeId))
	end

	-- The docs: TeleportInitFailed fires on the server and the client when a request fails and the player does
	-- not leave. It hands back options made to retry the same destination.
	TeleportService.TeleportInitFailed:Connect(function(player, result, message, placeId, options)
		local text = string.format("result=%s placeId=%s message=%s", tostring(result), tostring(placeId), tostring(message))
		print("[TravelDoors] TeleportInitFailed on the server: " .. player.Name .. " " .. text)
		player:SetAttribute("BETA_TravelLast", text)
		local door = busy[player]
		if options and door then
			local wait = if result == Enum.TeleportResult.Flooded then Config.floodDelay else Config.retryDelay
			task.delay(wait, function()
				attempt(player, door, 2, options)
			end)
		end
	end)

	Players.PlayerRemoving:Connect(function(player)
		lastTry[player] = nil
		busy[player] = nil
	end)

	print(string.format("[TravelDoors] %d door(s) built, %d standing", built, #holder:GetChildren()))
	return holder
end

Doors.Config = Config

return Doors
