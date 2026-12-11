--!nonstrict
-- StarterPlayerScripts/BetaClient/BagClient
-- Pass 90: the bag is where the cards and the owner's hoverboard live now. No button sits on the game view
-- except the bottom row, and the board slot exists only for UserId 12141030203.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local player = Players.LocalPlayer
local gui = player:WaitForChild("PlayerGui")
local OWNER_ID = 12141030203

local snipe = gui:WaitForChild("SnipeHud", 30)
if not snipe then
	return "BagClient: no SnipeHud"
end

local panel = nil

local function slot(parent, y, label, note, action)
	local b = Instance.new("TextButton")
	b.Name = label
	b.Position = UDim2.fromOffset(12, y)
	b.Size = UDim2.new(1, -24, 0, 56)
	b.BackgroundColor3 = Color3.fromRGB(26, 22, 26)
	b.Text = ""
	b.Parent = parent
	local c = Instance.new("UICorner")
	c.CornerRadius = UDim.new(0, 10)
	c.Parent = b
	local st = Instance.new("UIStroke")
	st.Color = Color3.fromRGB(186, 146, 84)
	st.Thickness = 1.2
	st.Parent = b
	local t = Instance.new("TextLabel")
	t.BackgroundTransparency = 1
	t.Position = UDim2.fromOffset(12, 6)
	t.Size = UDim2.new(1, -24, 0, 24)
	t.Font = Enum.Font.GothamBold
	t.TextSize = 16
	t.TextXAlignment = Enum.TextXAlignment.Left
	t.TextColor3 = Color3.fromRGB(246, 240, 230)
	t.Text = label
	t.Parent = b
	local n = Instance.new("TextLabel")
	n.BackgroundTransparency = 1
	n.Position = UDim2.fromOffset(12, 30)
	n.Size = UDim2.new(1, -24, 0, 20)
	n.Font = Enum.Font.Gotham
	n.TextSize = 13
	n.TextXAlignment = Enum.TextXAlignment.Left
	n.TextColor3 = Color3.fromRGB(214, 201, 176)
	n.Text = note
	n.Parent = b
	b.Activated:Connect(action)
	return b
end

local function open()
	if panel then
		panel.Visible = true
		return
	end
	panel = Instance.new("Frame")
	panel.Name = "HG_Bag"
	panel.AnchorPoint = Vector2.new(0.5, 0.5)
	panel.Position = UDim2.fromScale(0.5, 0.5)
	panel.Size = UDim2.fromOffset(340, 220)
	panel.BackgroundColor3 = Color3.fromRGB(18, 20, 26)
	panel.Parent = snipe
	local c = Instance.new("UICorner")
	c.CornerRadius = UDim.new(0, 12)
	c.Parent = panel
	local st = Instance.new("UIStroke")
	st.Color = Color3.fromRGB(186, 146, 84)
	st.Parent = panel
	local title = Instance.new("TextLabel")
	title.BackgroundTransparency = 1
	title.Position = UDim2.fromOffset(14, 8)
	title.Size = UDim2.new(1, -28, 0, 24)
	title.Font = Enum.Font.GothamBold
	title.TextSize = 15
	title.TextXAlignment = Enum.TextXAlignment.Left
	title.TextColor3 = Color3.fromRGB(246, 240, 230)
	title.Text = "BAG"
	title.Parent = panel
	slot(panel, 40, "CARDS", "Your girls, their bond and their pages", function()
		local f = _G.HG_openCards
		if f then
			f()
		end
	end)
	if player.UserId == OWNER_ID then
		slot(panel, 104, "BOARD", "Hoverboard: equip, ride, put away", function()
			local r = ReplicatedStorage:FindFirstChild("HGBoard")
			if r then
				r:FireServer("Toggle")
			end
		end)
	end
	local close = Instance.new("TextButton")
	close.AnchorPoint = Vector2.new(0.5, 1)
	close.Position = UDim2.new(0.5, 0, 1, -8)
	close.Size = UDim2.fromOffset(100, 26)
	close.BackgroundColor3 = Color3.fromRGB(26, 22, 26)
	close.Font = Enum.Font.GothamBold
	close.TextSize = 13
	close.TextColor3 = Color3.fromRGB(246, 240, 230)
	close.Text = "CLOSE"
	close.Parent = panel
	local cc = Instance.new("UICorner")
	cc.CornerRadius = UDim.new(0, 8)
	cc.Parent = close
	close.Activated:Connect(function()
		panel.Visible = false
	end)
end

-- the panel is built once at start and hides, so a test can show it without a synthetic click
open()
panel.Visible = false

_G.HG_openBag = open

local bagButton = snipe:FindFirstChild("BAG", true)
if bagButton and bagButton:IsA("TextButton") then
	bagButton.Activated:Connect(open)
	print(string.format("[Bag] ready: CARDS slot for everyone, BOARD slot only for %d", OWNER_ID))
end

return "BagClient ready"
