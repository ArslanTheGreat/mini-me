-- Links the two lit ring gates to the descent places.
local Players = game:GetService("Players")
local ServerStorage = game:GetService("ServerStorage")
local TeleportService = game:GetService("TeleportService")
-- Map places have no BETA town (HG_Town_G0): skip the ring gates instead of waiting forever.
local mapInfo = game:GetService("ReplicatedStorage"):FindFirstChild("HG_Beta_PlaceInfo")
local mapKey = mapInfo and mapInfo:FindFirstChild("MapKey")
if not mapKey or not mapKey:IsA("StringValue") or mapKey.Value ~= "BETA" then
	print("[HG_GateLinks] map place " .. tostring(mapKey and mapKey.Value) .. ": ring gates are not here, links skipped")
	return
end
local TOWN = workspace:WaitForChild("HG_Town_G0")
local CONFIG = require(script.Parent:WaitForChild("PlaceLinks"))
local SAVE = require(script.Parent:WaitForChild("Save"))
local COOLDOWN = 3
local last = {}
local testOpen = ServerStorage:FindFirstChild("HG_GateLinks_OpenForTest")

local function findGate(name)
	return TOWN:FindFirstChild(name, true) or workspace:FindFirstChild(name, true)
end

local function isOpen(player, gate, link)
	if typeof(player) ~= "Instance" or typeof(gate) ~= "Instance" or type(link) ~= "table" then
		return false
	end
	if testOpen and testOpen:IsA("BoolValue") and testOpen.Value then return true end
	if player:GetAttribute(link.UnlockAttribute) == true then return true end
	if gate:GetAttribute("Open") == true then return true end
	local step = player:GetAttribute("QuestStep") or 0
	if link.GateName == "RingGate_2" and step >= 6 then return true end
	if link.GateName == "RingGate_3" and player:GetAttribute("DeepBloomDone") == true then return true end
	return false
end

local function setPrompt(prompt, link, open)
	if typeof(prompt) ~= "Instance" then
		return
	end
	if type(link) ~= "table" then
		link = {}
	end
	local label = if type(link.Label) == "string" then link.Label else "Ring"
	prompt.Enabled = true
	prompt.MaxActivationDistance = 18
	prompt.RequiresLineOfSight = false
	prompt.HoldDuration = 0
	if open then
		prompt.ActionText = "Enter"
		prompt.ObjectText = label
	elseif link.PlaceId == 0 then
		prompt.ActionText = "Examine"
		prompt.ObjectText = label.." (link pending)"
	else
		prompt.ActionText = "Examine"
		prompt.ObjectText = "Sealed ring"
	end
end

local function linkGate(link)
	local gate = findGate(link.GateName)
	if not gate then warn("[HG_GateLinks] missing "..link.GateName); return end
	local prompt = gate:FindFirstChildOfClass("ProximityPrompt")
	if not prompt then
		prompt = Instance.new("ProximityPrompt")
		prompt.Parent = gate
	end
	local function refresh(player)
		setPrompt(prompt, link, isOpen(player, gate, link))
	end
	prompt.Triggered:Connect(function(player)
		local now = os.clock()
		if last[player] and now - last[player] < COOLDOWN then return end
		last[player] = now
		if not isOpen(player, gate, link) then
			SAVE.toast(player, "The ring is sealed. Finish the job that lights it.")
			return
		end
		if link.PlaceId == 0 then
			SAVE.toast(player, "The link to "..link.Label.." is not ready yet.")
			return
		end
		SAVE.save(player)
		SAVE.toast(player, "The ring carries you to "..link.Label..".")
		task.wait(0.2)
		local ok, err = pcall(function()
			TeleportService:TeleportAsync(link.PlaceId, {player})
		end)
		if not ok then
			warn("[HG_GateLinks] teleport to "..link.Label.." failed: "..tostring(err))
			SAVE.toast(player, "The ring could not open. Try again.")
		end
	end)
	local function watch(player)
		player.AttributeChanged:Connect(function(name)
			if name == link.UnlockAttribute or name == "QuestStep" or name == "DeepBloomDone" then
				refresh(player)
			end
		end)
		refresh(player)
	end
	for _, player in ipairs(Players:GetPlayers()) do watch(player) end
	Players.PlayerAdded:Connect(watch)
	if testOpen and testOpen:IsA("BoolValue") then
		testOpen.Changed:Connect(function()
			for _, player in ipairs(Players:GetPlayers()) do refresh(player) end
		end)
	end
end

for _, link in ipairs({CONFIG.HollowLanterns, CONFIG.LostMeridian}) do
	linkGate(link)
end
Players.PlayerRemoving:Connect(function(player) last[player] = nil end)
TOWN:SetAttribute("GateLinksReady", true)
print("[HG_GateLinks] gates ready")
