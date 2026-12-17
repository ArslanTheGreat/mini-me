--!nonstrict
-- StarterPlayerScripts/BetaClient/WalletHud
-- Pass 15 round 15: one balance readout. HG_Hud top-left already shows Shards, Glimmer and Lumen,
-- so WalletHud no longer draws a second column or a large SHARDS pill. This module keeps the
-- `_G.HG_WalletPop` break cue, which now flashes the HG_Hud Shards chip instead.

local Players = game:GetService("Players")
local player = Players.LocalPlayer
local playerGui = player:WaitForChild("PlayerGui")

local function pop(name: string)
	local bar = playerGui:FindFirstChild("HG_Hud")
	local strip = bar and bar:FindFirstChild("Bar")
	local label = strip and strip:FindFirstChild(name)
	if not label or not label:IsA("TextLabel") then
		return
	end
	local color = label.TextColor3
	label.TextColor3 = Color3.fromRGB(255, 248, 220)
	task.delay(0.12, function()
		if label.Parent then
			label.TextColor3 = color
		end
	end)
end

_G.HG_WalletPop = pop

print("[WalletHud] balance readout stays in HG_Hud; wallet pop hook ready")
