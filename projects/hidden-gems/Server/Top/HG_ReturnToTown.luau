local Players = game:GetService("Players")
local TeleportService = game:GetService("TeleportService")
local TOWN_PLACE_ID = 102583151469622
local COOLDOWN = 3
local last = {}
local function waitFor(parent, name, seconds)
	if typeof(parent) ~= "Instance" then
		return nil
	end
	if type(name) ~= "string" then
		return nil
	end
	if type(seconds) ~= "number" or seconds ~= seconds or seconds < 0 or seconds == math.huge then
		seconds = 5
	end
	local ok, found = pcall(function()
		return parent:WaitForChild(name, seconds)
	end)
	if ok and found then
		return found
	end
	return parent:FindFirstChild(name)
end

local model = waitFor(workspace, "HG_Beta_Link", 10)
local pad = model and waitFor(model, "ReturnPad", 5)
local prompt = pad and waitFor(pad, "ReturnPrompt", 5)
if not (prompt and prompt:IsA("ProximityPrompt")) then
	warn("[HG_Beta_Link] no return pad prompt found")
	return
end
local info = waitFor(game:GetService("ReplicatedStorage"), "HG_Beta_PlaceInfo", 10)
local displayValue = info and waitFor(info, "DisplayName", 5)
local display = if displayValue and displayValue:IsA("StringValue") and type(displayValue.Value) == "string" and displayValue.Value ~= "" then displayValue.Value else "Lost Meridian"
prompt.Triggered:Connect(function(player)
	local now = os.clock()
	if last[player] and now - last[player] < COOLDOWN then return end
	last[player] = now
	local ok, err = pcall(function()
		TeleportService:TeleportAsync(TOWN_PLACE_ID, {player})
	end)
	if not ok then
		last[player] = nil
		warn("[HG_Beta_Link] return teleport failed: "..tostring(err))
		prompt.ActionText = "Return failed"
		task.delay(2, function()
			if prompt.Parent then
				prompt.ActionText = "Return to Wellmouth"
			end
		end)
	end
end)
Players.PlayerRemoving:Connect(function(player) last[player] = nil end)
model:SetAttribute("ReturnReady", true)
print("[HG_Beta_Link] "..display.." return link ready to town "..TOWN_PLACE_ID)
