--!nonstrict
-- StarterPlayerScripts/BetaClient/WalletHud
-- Three currencies, but a chip appears only once the player has held some of it.
-- Phone first: one column at the top right, large text, calm dark panels.

local Players = game:GetService("Players")
local player = Players.LocalPlayer
local TweenService = game:GetService("TweenService")

local CHIPS = {
	{ attr = "W_Shards", name = "Shards", colour = Color3.fromRGB(255, 196, 120) },
	{ attr = "W_Glimmer", name = "Glimmer", colour = Color3.fromRGB(176, 132, 242) },
	{ attr = "W_Lumen", name = "Lumen", colour = Color3.fromRGB(120, 224, 230) },
}

local gui = Instance.new("ScreenGui")
gui.Name = "WalletHud"
gui.ResetOnSpawn = false
gui.IgnoreGuiInset = true
gui.ZIndexBehavior = Enum.ZIndexBehavior.Sibling
gui.Parent = player:WaitForChild("PlayerGui")

local rows = {}
for index, chip in ipairs(CHIPS) do
	local row = Instance.new("Frame")
	row.Name = chip.name
	row.AnchorPoint = Vector2.new(1, 0)
	row.Position = UDim2.new(1, -12, 0, 196 + (index - 1) * 44)
	row.Size = UDim2.new(0, 190, 0, 38)
	row.BackgroundColor3 = Color3.fromRGB(26, 22, 26)
	row.BackgroundTransparency = 0.18
	row.BorderSizePixel = 0
	row.Visible = false
	row.Parent = gui

	local corner = Instance.new("UICorner")
	corner.CornerRadius = UDim.new(0, 8)
	corner.Parent = row

	local dot = Instance.new("Frame")
	dot.Size = UDim2.new(0, 10, 0, 10)
	dot.Position = UDim2.new(0, 10, 0.5, -5)
	dot.BackgroundColor3 = chip.colour
	dot.BorderSizePixel = 0
	dot.Parent = row
	local dotCorner = Instance.new("UICorner")
	dotCorner.CornerRadius = UDim.new(1, 0)
	dotCorner.Parent = dot

	local label = Instance.new("TextLabel")
	label.Name = "Amount"
	label.Position = UDim2.new(0, 28, 0, 0)
	label.Size = UDim2.new(1, -36, 1, 0)
	label.BackgroundTransparency = 1
	label.Font = Enum.Font.GothamBold
	label.TextSize = 21
	label.TextXAlignment = Enum.TextXAlignment.Right
	label.TextColor3 = chip.colour
	label.Text = chip.name .. " 0"
	label.Parent = row

	-- pass 153: one short pop on a break, no shake. The scale is 1 until the pop, so the layout never moves.
	local scale = Instance.new("UIScale")
	scale.Scale = 1
	scale.Parent = row

	rows[chip.attr] = { row = row, label = label, chip = chip, scale = scale }
end

-- Pass 153: the break cue. MineLifeClient calls this when the Impact remote says a seam broke.
local function pop(name: string)
	for _, entry in pairs(rows) do
		if entry.chip.name == name then
			local scale = entry.scale
			if not scale then
				return
			end
			TweenService:Create(scale, TweenInfo.new(0.08, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), { Scale = 1.14 }):Play()
			task.delay(0.1, function()
				TweenService:Create(scale, TweenInfo.new(0.14, Enum.EasingStyle.Quad, Enum.EasingDirection.In), { Scale = 1 }):Play()
			end)
			return
		end
	end
end

_G.HG_WalletPop = pop

local function refresh(attr)
	local entry = rows[attr]
	if not entry then
		return
	end
	local amount = tonumber(player:GetAttribute(attr)) or 0
	entry.row.Visible = amount > 0
	entry.label.Text = string.format("%s %d", entry.chip.name, math.floor(amount))
end

for attr in pairs(rows) do
	player:GetAttributeChangedSignal(attr):Connect(function()
		refresh(attr)
	end)
	refresh(attr)
end

print("[WalletHud] wallet chips ready: Shards, Glimmer, Lumen, shown only when held")
