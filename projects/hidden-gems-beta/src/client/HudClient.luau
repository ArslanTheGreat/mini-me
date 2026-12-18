local H = require(game.ReplicatedStorage.Shared.HudLayout)
local Notices = require(script.Parent.HudNotices)
--!nonstrict
-- StarterPlayerScripts/BetaClient/HudClient
-- Pass 66: one HUD bar that reads on a phone, buttons that pop when pressed, and plain words on the
-- bench and the Deep Well. Nothing here is a new currency: it only shows what the game already holds.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local TweenService = game:GetService("TweenService")

local player = Players.LocalPlayer
local gui = player:WaitForChild("PlayerGui")
local CloseButton = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("CloseButton"))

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

local strip=Instance.new("Frame")
strip.Name="Bar"
strip.BackgroundTransparency=1
strip.Parent=bar
local chips={}
for _,entry in {{"Shards","◆",Color3.fromRGB(255,206,122)},{"Glimmer","✦",Color3.fromRGB(190,156,245)},{"Lumen","●",Color3.fromRGB(120,224,230)},{"ClaimTrickle","+",Color3.fromRGB(245,232,182)},{"BETA_Cores","C",Color3.fromRGB(170,226,174)}} do
	local label=Instance.new("TextLabel")
	label.Name=entry[1]
	label.Font=Enum.Font.BuilderSansBold
	label.TextSize=H.Font
	label.TextColor3=entry[3]
	label.BackgroundColor3=Color3.fromRGB(22,19,22)
	label.Parent=strip
	Instance.new("UICorner",label).CornerRadius=UDim.new(0,H.Radius)
	table.insert(chips,{label=label,icon=entry[2]})
end
local CHIP_SOURCE = {
	Shards = { "W_Shards", "BETA_Shards", "Shards" },
	Glimmer = { "W_Glimmer", "BETA_Glimmer", "Glimmer" },
	Lumen = { "W_Lumen", "BETA_Lumen", "Lumen" },
	ClaimTrickle = { "ClaimTrickle" },
}

local function read(name, fallback)
	for _, key in ipairs(CHIP_SOURCE[name] or { name }) do
		local v = player:GetAttribute(key)
		if v == nil then
			local stats = player:FindFirstChild("leaderstats")
			local s = stats and stats:FindFirstChild(key)
			v = s and s.Value
		end
		local number = if type(v) == "number" or type(v) == "string" then tonumber(v) else nil
		if type(number) == "number" and number == number and number ~= math.huge and number ~= -math.huge then
			return number
		end
	end
	return fallback
end

local function compact(n)
	if type(n) ~= "number" or n ~= n or n == math.huge or n == -math.huge then n = 0 end
	local i=1
	while n>=H.Radix and i<#H.Units do n/=H.Radix i+=1 end
	return tostring(math.floor(n*H.Precision)/H.Precision)..H.Units[i]
end
local function refresh()
	local byName = {}
	for _,chip in ipairs(chips) do
		local t = chip.label
		byName[t.Name] = chip
		t.Text = chip.icon.." "..compact(read(t.Name,0))
		t.Visible = false
	end
	-- Pass 200: the currency strip is four slots in the top left, read in a fixed order so the group
	-- never jumps. Shards and Glimmer always show; the third slot shows Lumen, then the core count,
	-- then the claim trickle. The heart and the health number hold the fourth slot.
	local third = byName.ClaimTrickle
	for _,name in ipairs({"Lumen","BETA_Cores"}) do
		if read(name,0) > 0 then
			third = byName[name]
			break
		end
	end
	local order = { byName.Shards, byName.Glimmer, third }
	for index,chip in ipairs(order) do
		if chip then
			local dx,dy = H.chipSlot(index)
			chip.label.Position = UDim2.fromOffset(dx,dy)
			chip.label.Size = UDim2.fromOffset(H.ChipW,H.ChipH)
			chip.label.Visible = true
		end
	end
end
local function placeStrip(p)
	if type(p) ~= "table" then
		return
	end
	if type(p.resources) ~= "table" then
		p.resources = {}
	end
	H.pinLeft(strip,p.resources)
	refresh()
end
H.bind(bar,placeStrip)
local function pop(button)
	if typeof(button) ~= "Instance" then
		return
	end
	local stroke = button:FindFirstChildOfClass("UIStroke")
	if stroke then
		local c = stroke.Color
		stroke.Color = Color3.fromRGB(246, 220, 170)
		task.delay(H.PulseTime, function()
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
	if type(title) ~= "string" then
		title = "Panel"
	end
	if type(lines) ~= "table" then
		lines = {}
	end
	local safeLines = {}
	for _, line in ipairs(lines) do
		if type(line) == "string" or type(line) == "number" then
			table.insert(safeLines, tostring(line))
		end
	end
	lines = safeLines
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
	-- Pass 144: the one close button, 100 x 26 in the top right corner, from Shared/CloseButton
	local close = CloseButton.make(p)
	close.Activated:Connect(function()
		p:Destroy()
	end)
	return p
end

-- Pass 90: BENCH and DEEP WELL leave the screen. The bench and the well carry their own prompt in the world,
-- and the left side keeps the health bar alone.
-- The card row also leaves: the party lives in the bag now.


_G.HG_panel = panel

refresh()

wirePops()
player.AttributeChanged:Connect(function()
	refresh()
	
end)
task.spawn(function()
	while true do
		task.wait(H.Refresh)
		refresh()
		
		wirePops()
	end
end)

print("[Hud] bar ready: Shards, Glimmer, Lumen when held, claim trickle; no bench, well or cards button on the view")

