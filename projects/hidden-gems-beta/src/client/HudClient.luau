--!nonstrict
-- StarterPlayerScripts/BetaClient/HudClient
-- Pass 66: one HUD bar that reads on a phone, buttons that pop when pressed, and plain words on the
-- bench and the Deep Well. Nothing here is a new currency: it only shows what the game already holds.

local Players = game:GetService("Players")
local TweenService = game:GetService("TweenService")
local UserInputService = game:GetService("UserInputService")

local player = Players.LocalPlayer
local gui = player:WaitForChild("PlayerGui")

-- Pass 123: the Roblox backpack hotbar printed raw instance names (HG_Pickaxe, Starter pick, Hoverboard)
-- right where our own bar sits, so it is off. One row owns the bottom of the screen: ours.
local ok = pcall(function()
	game:GetService("StarterGui"):SetCoreGuiEnabled(Enum.CoreGuiType.Backpack, false)
end)
if not ok then
	print("[Hud] the core backpack GUI could not be turned off on this client")
end

local bar = Instance.new("ScreenGui")
bar.Name = "HG_Hud"
bar.ResetOnSpawn = false
bar.IgnoreGuiInset = true
bar.DisplayOrder = 5
bar.Parent = gui

-- Pass 108: a currency is an icon plus a number, not a word. The four icons are drawn by
-- scripts/make_hud_atlas.py into assets/hud/currency-atlas.png (128x32, four 32x32 cells).
-- ONE LINE TO CHANGE when that atlas is uploaded: set ICON_IMAGE to "rbxassetid://<id>". The rects below
-- already match assets/hud/currency-atlas.json, so nothing else moves.
local ICON_IMAGE = "rbxasset://textures/ui/GuiImagePlaceholder.png"
local ICON_RECT = {
	gem = Rect.new(0, 0, 32, 32),
	shard = Rect.new(32, 0, 32, 32),
	lumen = Rect.new(64, 0, 32, 32),
	glimmer = Rect.new(96, 0, 32, 32),
}

local function chip(parent, x, w, label, colour, icon)
	local f = Instance.new("Frame")
	f.Name = label
	-- the currency word lives here, not in the visible text
	f:SetAttribute("Currency", label)
	f.Position = UDim2.new(0, x, 0, 0)
	-- Pass 83: a quarter of the strip each, so four chips fit at any screen width
	f.Size = UDim2.new(0.25, -5, 1, 0)
	f.BackgroundColor3 = Color3.fromRGB(22, 19, 22)
	f.BackgroundTransparency = 0.12
	f.Parent = parent
	local c = Instance.new("UICorner")
	c.CornerRadius = UDim.new(0, 8)
	c.Parent = f
	local s = Instance.new("UIStroke")
	s.Color = colour
	s.Thickness = 1.2
	s.Transparency = 0.25
	s.Parent = f
	local iconLabel = Instance.new("ImageLabel")
	iconLabel.Name = "Icon"
	iconLabel.BackgroundTransparency = 1
	iconLabel.Image = ICON_IMAGE
	iconLabel.ImageRectOffset = ICON_RECT[icon].Position
	iconLabel.ImageRectSize = ICON_RECT[icon].Size
	iconLabel.Size = UDim2.new(0, 18, 0, 18)
	iconLabel.Position = UDim2.new(0, 6, 0.5, -9)
	iconLabel.Parent = f
	local t = Instance.new("TextLabel")
	t.Name = "Value"
	t.BackgroundTransparency = 1
	t.Position = UDim2.new(0, 28, 0, 0)
	t.Size = UDim2.new(1, -32, 1, 0)
	t.Font = Enum.Font.GothamBold
	t.TextScaled = true
	t.TextXAlignment = Enum.TextXAlignment.Left
	t.TextColor3 = Color3.fromRGB(246, 240, 230)
	t.Text = "0"
	t.Parent = f
	return f, t
end

-- the bar sits below the notch, with a safe margin
local strip = Instance.new("Frame")
strip.Name = "Bar"
strip.Position = UDim2.new(0, 14, 0, 174)
strip.Size = UDim2.new(1, -28, 0, 34)
strip.BackgroundTransparency = 1
strip.Parent = bar
local row = Instance.new("UIListLayout")
row.FillDirection = Enum.FillDirection.Horizontal
row.Padding = UDim.new(0, 6)
row.Parent = strip

local shardChip, shardText = chip(strip, 0, 108, "SHARDS", Color3.fromRGB(186, 146, 84), "shard")
local glimmerChip, glimmerText = chip(strip, 0, 104, "GLIMMER", Color3.fromRGB(120, 170, 180), "glimmer")
local lumenChip, lumenText = chip(strip, 0, 96, "LUMEN", Color3.fromRGB(210, 190, 120), "lumen")
local claimChip, claimText = chip(strip, 0, 120, "CLAIM", Color3.fromRGB(150, 140, 120), "gem")
lumenChip.Visible = false

local function read(name, fallback)
	local v = player:GetAttribute(name)
	if v == nil then
		local stats = player:FindFirstChild("leaderstats")
		local s = stats and stats:FindFirstChild(name)
		v = s and s.Value
	end
	return tonumber(v) or fallback
end

local function refresh()
	-- the number only: the icon carries the currency
	shardText.Text = tostring(read("Shards", 0))
	glimmerText.Text = tostring(read("Glimmer", 0))
	local lumen = read("Lumen", 0)
	lumenChip.Visible = lumen > 0
	lumenText.Text = tostring(lumen)
	claimText.Text = "+" .. tostring(read("ClaimTrickle", 0))
end

-- the card row: the three party cards, small, at the end of the bar
local cardRow = Instance.new("Frame")
cardRow.Name = "Card row"
cardRow.Position = UDim2.new(0, 14, 0, 216)
cardRow.Size = UDim2.new(0, 132, 0, 44)
cardRow.BackgroundTransparency = 1
cardRow.Parent = bar
local cardList = Instance.new("UIListLayout")
cardList.FillDirection = Enum.FillDirection.Horizontal
cardList.Padding = UDim.new(0, 4)
cardList.Parent = cardRow

local function refreshCards()
	for _, c in ipairs(cardRow:GetChildren()) do
		if c:IsA("Frame") then
			c:Destroy()
		end
	end
	local party = player:GetAttribute("Cards_party")
	local ids = {}
	for id in string.gmatch(tostring(party or ""), "[^,]+") do
		table.insert(ids, id)
	end
	for i = 1, 3 do
		local f = Instance.new("Frame")
		f.Size = UDim2.new(0, 40, 0, 44)
		f.BackgroundColor3 = Color3.fromRGB(26, 22, 26)
		f.BackgroundTransparency = 0.15
		f.Parent = cardRow
		local c = Instance.new("UICorner")
		c.CornerRadius = UDim.new(0, 6)
		c.Parent = f
		local t = Instance.new("TextLabel")
		t.BackgroundTransparency = 1
		t.Size = UDim2.fromScale(1, 1)
		t.Font = Enum.Font.GothamBold
		t.TextScaled = true
		t.TextColor3 = Color3.fromRGB(214, 201, 176)
		t.Text = ids[i] and string.upper(string.sub(ids[i], 1, 2)) or "·"
		t.Parent = f
	end
end

-- ---------------------------------------------------------------- button pops
local function pop(button)
	local base = button.Size
	local t = TweenService:Create(button, TweenInfo.new(0.06), { Size = UDim2.new(base.X.Scale, base.X.Offset * 0.93, base.Y.Scale, base.Y.Offset * 0.93) })
	t:Play()
	task.delay(0.07, function()
		TweenService:Create(button, TweenInfo.new(0.12), { Size = base }):Play()
	end)
	local stroke = button:FindFirstChildOfClass("UIStroke")
	if stroke then
		local c = stroke.Color
		stroke.Color = Color3.fromRGB(246, 220, 170)
		task.delay(0.1, function()
			stroke.Color = c
		end)
	end
end

local function wirePops()
	-- Pass 90: SWING, CARDS and QUALITY are gone from the game view, so they leave this list too
	local names = { "BAG", "GEMS", "PARTY", "MAP", "SHOP", "SET" }
	for _, g in ipairs(gui:GetChildren()) do
		if g:IsA("ScreenGui") then
			for _, d in ipairs(g:GetDescendants()) do
				if d:IsA("TextButton") then
					for _, n in ipairs(names) do
						if d.Name == n or d.Text == n then
							if not d:GetAttribute("PopWired") then
								d:SetAttribute("PopWired", true)
								d.Activated:Connect(function()
									pop(d)
								end)
							end
							break
						end
					end
				end
			end
		end
	end
end

-- ---------------------------------------------------------------- bench and well panels
local function panel(title, lines)
	local p = Instance.new("Frame")
	p.Name = "Panel " .. title
	p.AnchorPoint = Vector2.new(0.5, 0.5)
	p.Position = UDim2.fromScale(0.5, 0.5)
	p.Size = UDim2.new(0, 320, 0, 300)
	p.BackgroundColor3 = Color3.fromRGB(18, 15, 18)
	p.BackgroundTransparency = 0.04
	p.Parent = bar
	local c = Instance.new("UICorner")
	c.CornerRadius = UDim.new(0, 12)
	c.Parent = p
	local s = Instance.new("UIStroke")
	s.Color = Color3.fromRGB(186, 146, 84)
	s.Thickness = 1.4
	s.Parent = p
	local t = Instance.new("TextLabel")
	t.BackgroundTransparency = 1
	t.Position = UDim2.new(0, 16, 0, 12)
	t.Size = UDim2.new(1, -32, 0, 28)
	t.Font = Enum.Font.GothamBold
	t.TextSize = 18
	t.TextXAlignment = Enum.TextXAlignment.Left
	t.TextColor3 = Color3.fromRGB(246, 240, 230)
	t.Text = title
	t.Parent = p
	local body = Instance.new("TextLabel")
	body.BackgroundTransparency = 1
	body.Position = UDim2.new(0, 16, 0, 46)
	body.Size = UDim2.new(1, -32, 1, -100)
	body.Font = Enum.Font.Gotham
	body.TextSize = 14
	body.TextWrapped = true
	body.TextXAlignment = Enum.TextXAlignment.Left
	body.TextYAlignment = Enum.TextYAlignment.Top
	body.TextColor3 = Color3.fromRGB(214, 201, 176)
	body.Text = table.concat(lines, "\n\n")
	body.Parent = p
	local close = Instance.new("TextButton")
	close.AnchorPoint = Vector2.new(0.5, 1)
	close.Position = UDim2.new(0.5, 0, 1, -12)
	close.Size = UDim2.new(0, 120, 0, 34)
	close.BackgroundColor3 = Color3.fromRGB(26, 22, 26)
	close.Font = Enum.Font.GothamBold
	close.TextSize = 14
	close.TextColor3 = Color3.fromRGB(246, 240, 230)
	close.Text = "CLOSE"
	close.Parent = p
	local cc = Instance.new("UICorner")
	cc.CornerRadius = UDim.new(0, 8)
	cc.Parent = close
	close.Activated:Connect(function()
		p:Destroy()
	end)
	return p
end

local function smallButton(text, y)
	local b = Instance.new("TextButton")
	b.Name = text
	b.AnchorPoint = Vector2.new(0, 1)
	b.Position = UDim2.new(0, 12, 1, y)
	b.Size = UDim2.new(0, 104, 0, 34)
	b.BackgroundColor3 = Color3.fromRGB(26, 22, 26)
	b.BackgroundTransparency = 0.15
	b.Font = Enum.Font.GothamBold
	b.TextSize = 13
	b.TextColor3 = Color3.fromRGB(246, 240, 230)
	b.Text = text
	b.Parent = bar
	local c = Instance.new("UICorner")
	c.CornerRadius = UDim.new(0, 8)
	c.Parent = b
	local s = Instance.new("UIStroke")
	s.Color = Color3.fromRGB(186, 146, 84)
	s.Thickness = 1.2
	s.Parent = b
	return b
end

-- Pass 90: BENCH and DEEP WELL leave the screen. The bench and the well carry their own prompt in the world,
-- and the left side keeps the health bar alone.
-- The card row also leaves: the party lives in the bag now.
cardRow.Visible = false

_G.HG_panel = panel

refresh()
refreshCards()
wirePops()
player.AttributeChanged:Connect(function()
	refresh()
	refreshCards()
end)
task.spawn(function()
	while true do
		task.wait(2)
		refresh()
		refreshCards()
		wirePops()
	end
end)

print("[Hud] bar ready: Shards, Glimmer, Lumen when held, claim trickle; no bench, well or cards button on the view")
