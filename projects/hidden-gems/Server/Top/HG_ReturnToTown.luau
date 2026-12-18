local Players = game:GetService("Players")
local TeleportService = game:GetService("TeleportService")
local TOWN_PLACE_ID = 102583151469622
local COOLDOWN = 3
local last = {}
local model = workspace:WaitForChild("HG_Beta_Link")
local prompt = model:WaitForChild("ReturnPad"):WaitForChild("ReturnPrompt")
local display = game:GetService("ReplicatedStorage"):WaitForChild("HG_Beta_PlaceInfo"):WaitForChild("DisplayName").Value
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
