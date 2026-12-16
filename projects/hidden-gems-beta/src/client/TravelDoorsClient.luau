--!nonstrict
-- StarterPlayer/StarterPlayerScripts/BetaClient/TravelDoorsClient
-- Pass 119: the client half of the two travel doors. The server asks Roblox to move the player; this script
-- listens for TeleportInitFailed on the client, prints the exact answer, and shows the one line the player
-- needs. The wording comes from the server's Config, through the HG_TravelDoors attribute, so there is one copy.

local Players = game:GetService("Players")
local TeleportService = game:GetService("TeleportService")

local player = Players.LocalPlayer
local playerGui = player:WaitForChild("PlayerGui")

local FALLBACK = "This route is not open yet."
local PENDING = "The route is still opening. Trying again."

local function wording(): string
	local holder = workspace:FindFirstChild("HG_TravelDoors")
	local text = holder and holder:GetAttribute("TravelMessage")
	if type(text) == "string" and text ~= "" then
		return text
	end
	return FALLBACK
end

local function showLine(text: string)
	local old = playerGui:FindFirstChild("HG_TravelLine")
	if old then
		old:Destroy() -- this is our own label from a moment ago, not world content
	end
	local gui = Instance.new("ScreenGui")
	gui.Name = "HG_TravelLine"
	gui.DisplayOrder = 60
	gui.IgnoreGuiInset = true
	gui.ResetOnSpawn = false
	gui.Parent = playerGui
	local label = Instance.new("TextLabel")
	label.BackgroundColor3 = Color3.fromRGB(26, 22, 24)
	label.BackgroundTransparency = 0.25
	label.BorderSizePixel = 0
	label.AnchorPoint = Vector2.new(0.5, 1)
	label.Position = UDim2.fromScale(0.5, 0.86)
	label.Size = UDim2.fromScale(0.62, 0.09)
	label.Font = Enum.Font.GothamBold
	label.TextScaled = true
	label.TextColor3 = Color3.fromRGB(240, 226, 200)
	label.Text = text
	label.Parent = gui
	local corner = Instance.new("UICorner")
	corner.CornerRadius = UDim.new(0.25, 0)
	corner.Parent = label
	task.delay(4, function()
		if gui.Parent then
			gui.Parent = nil
		end
	end)
end

TeleportService.TeleportInitFailed:Connect(function(who, result, message, placeId)
	print(string.format("[TravelDoors] client saw TeleportInitFailed: player=%s result=%s placeId=%s message=%s",
		tostring(who and who.Name), tostring(result), tostring(placeId), tostring(message)))
	if who == player then
		if player:GetAttribute("BETA_TravelState") == "refused" then
			showLine(wording())
		else
			showLine(PENDING)
		end
	end
end)

player:GetAttributeChangedSignal("BETA_TravelState"):Connect(function()
	if player:GetAttribute("BETA_TravelState") == "refused" then
		showLine(wording())
	end
end)

print("[TravelDoors] client ready")
