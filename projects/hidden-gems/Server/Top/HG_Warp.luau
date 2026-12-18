--!nonstrict
-- ServerScriptService/HG_Warp
-- One server script for every warp pad. It finds the pads by name and by the WarpTo attribute,
-- gives each one a ProximityPrompt, and sends the player where Config.Warp says it may go.
-- No place id is written here: every id is read from ReplicatedStorage.Shared.Config.Warp.Places.
-- The same script goes into the two map places; there the Save module is missing and the save step is skipped.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local ServerScriptService = game:GetService("ServerScriptService")
local TeleportService = game:GetService("TeleportService")
local Workspace = game:GetService("Workspace")

local Config = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Config"))

-- The readable name of each destination, for the prompt's ObjectText.
local READABLE = {
	Wellmouth = "Wellmouth",
	HollowLanterns = "Hollow Lanterns",
	LostMeridian = "Lost Meridian",
	DeepCaverns = "Deep Caverns",
}

local PAD_PREFIX = "HG_Warp_"

-- The save module lives next to the village scripts in BETA. A map place has none, so the step is skipped.
local Save = nil
do
	local ok, mod = pcall(function()
		return require(ServerScriptService:WaitForChild("BetaServer", 3):WaitForChild("Save", 3))
	end)
	if ok then
		Save = mod
	end
end

-- Cooldown per player, in seconds, from Config.
local cooldown = {}

local function cooldownSeconds()
	local warp = Config.Warp
	local value = warp and warp.CooldownSeconds
	local n = if type(value) == "number" or type(value) == "string" then tonumber(value) else nil
	if n and n == n and n ~= math.huge and n ~= -math.huge and n > 0 then
		return n
	end
	return 8
end

local function tell(player, text)
	if typeof(player) ~= "Instance" then
		return
	end
	if Save and type(Save.toast) == "function" then
		local ok = pcall(Save.toast, player, text)
		if ok then
			return
		end
	end
	player:SetAttribute("BETA_Toast", text)
	player:SetAttribute("BETA_ToastAt", os.clock())
end

local function readableName(key)
	if type(key) ~= "string" then
		return "Travel"
	end
	local name = READABLE[key]
	if name then
		return name
	end
	return key
end

local function onTriggered(pad, player)
	if typeof(pad) ~= "Instance" or not pad:IsA("BasePart") or typeof(player) ~= "Instance" then
		return
	end
	local key = pad:GetAttribute("WarpTo")
	if type(key) ~= "string" then
		return
	end

	-- 1. Inside the cooldown: do nothing at all, no message.
	local now = os.clock()
	local until_ = cooldown[player.UserId]
	if until_ and now < until_ then
		return
	end

	-- 2. A route that is not in the table is not open yet.
	local warp = Config.Warp
	local rawPlaces = warp and warp.Places
	local places = if type(rawPlaces) == "table" then rawPlaces else {}
	local placeId = places[key]
	if placeId == nil then
		tell(player, "This route is not open yet.")
		return
	end
	if type(placeId) ~= "number" or placeId ~= placeId or placeId == math.huge or placeId == -math.huge then
		tell(player, "This route is not open yet.")
		return
	end

	-- 3. If Config has canWarp, ask it. A string back is a refusal to show.
	local canWarp = Config.canWarp
	if type(canWarp) == "function" then
		local ok, result = pcall(canWarp, player)
		if ok and type(result) == "string" and result ~= "" then
			tell(player, result)
			return
		end
	end

	-- 4. Save first when the place can save. A failed write stops the trip.
	if Save and type(Save.save) == "function" then
		local ok, written = pcall(Save.save, player)
		if not ok or not written then
			tell(player, "Could not save. Try again.")
			return
		end
	end

	-- 5. Teleport, and hold the cooldown until it lands.
	cooldown[player.UserId] = now + cooldownSeconds()
	local ok, err = pcall(function()
		TeleportService:TeleportAsync(placeId, { player })
	end)
	if not ok then
		cooldown[player.UserId] = nil
		tell(player, "The route is busy. Try again in a moment.")
		warn("[HG_Warp] teleport failed for " .. player.Name .. ": " .. tostring(err))
	end
end

local function setupPad(pad)
	local prompt = pad:FindFirstChild("WarpPrompt")
	if prompt and not prompt:IsA("ProximityPrompt") then
		prompt:Destroy()
		prompt = nil
	end
	if not prompt then
		prompt = Instance.new("ProximityPrompt")
		prompt.Name = "WarpPrompt"
		prompt.Parent = pad
	end
	prompt.ActionText = "Travel"
	prompt.ObjectText = readableName(pad:GetAttribute("WarpTo"))
	prompt.HoldDuration = 1
	prompt.MaxActivationDistance = 10
	prompt.RequiresLineOfSight = false
	prompt.Triggered:Connect(function(player)
		onTriggered(pad, player)
	end)
end

local pads = {}
for _, inst in ipairs(Workspace:GetDescendants()) do
	if inst:IsA("BasePart") and string.sub(inst.Name, 1, #PAD_PREFIX) == PAD_PREFIX then
		if inst:GetAttribute("WarpTo") ~= nil then
			table.insert(pads, inst)
		end
	end
end

for _, pad in ipairs(pads) do
	setupPad(pad)
end

Players.PlayerRemoving:Connect(function(player)
	cooldown[player.UserId] = nil
end)

print(string.format("[HG_Warp] ready: %d warp pads", #pads))