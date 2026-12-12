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
local catcher = nil -- pass 138: the full-screen button behind the panel that closes it on an outside tap
local refreshGems = nil -- set when the panel is built, called on every open so the list is never stale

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
		if catcher then
			catcher.Visible = true
		end
		if refreshGems then
			refreshGems()
		end
		return
	end
	-- Pass 138: a tap outside the bag closes it. The catcher is full screen and sits behind the panel.
	catcher = snipe:FindFirstChild("HG_BagCatcher")
	if not (catcher and catcher:IsA("TextButton")) then
		if catcher then
			catcher:Destroy()
		end
		catcher = Instance.new("TextButton")
		catcher.Name = "HG_BagCatcher"
		catcher.Size = UDim2.fromScale(1, 1)
		catcher.BackgroundTransparency = 1
		catcher.Text = ""
		catcher.AutoButtonColor = false
		catcher.Visible = false
		catcher.Parent = snipe
	end
	panel = Instance.new("Frame")
	panel.Name = "HG_Bag"
	panel.AnchorPoint = Vector2.new(0.5, 0.5)
	panel.Position = UDim2.fromScale(0.5, 0.5)
	panel.Size = UDim2.fromOffset(340, 284)
	panel.BackgroundColor3 = Color3.fromRGB(18, 20, 26)
	panel.Parent = snipe
	-- Pass 138: the panel is built hidden. The boot read below fills the gem counts while it stays closed,
	-- so the bag is never on screen at load; only a tap on the bag key shows it.
	panel.Visible = false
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
	-- Pass 127: the bag names the gems the player really holds, from the same saved list the GEMS panel reads.
	local gemsLine = Instance.new("TextLabel")
	gemsLine.Name = "GemsLine"
	gemsLine.BackgroundTransparency = 1
	gemsLine.AnchorPoint = Vector2.new(0, 1)
	gemsLine.Position = UDim2.new(0, 14, 1, -38)
	gemsLine.Size = UDim2.new(1, -28, 0, 20)
	gemsLine.Font = Enum.Font.Gotham
	gemsLine.TextSize = 12
	gemsLine.TextXAlignment = Enum.TextXAlignment.Left
	gemsLine.TextColor3 = Color3.fromRGB(140, 235, 200)
	gemsLine.Text = "Gems: reading the save..."
	gemsLine.Parent = panel

	local function readGems()
		local fn
		for attempt = 1, 20 do
			local remotes = ReplicatedStorage:FindFirstChild("ShopRemotes")
			fn = remotes and remotes:FindFirstChild("Gems")
			if fn then
				break
			end
			task.wait(0.5)
		end
		if not fn then
			gemsLine.Text = "Gems: the shop service is not up"
			return
		end
		local ok, result = pcall(function()
			return fn:InvokeServer()
		end)
		if not ok or not result then
			gemsLine.Text = "Gems: no answer from the save"
			return
		end
		local gems = result.gems or {}
		local parts = {}
		for index, gem in ipairs(gems) do
			if index > 3 then
				break
			end
			table.insert(parts, string.format("T%d %s", gem.tier or 1, gem.grade or "I"))
		end
		gemsLine.Text = string.format("Gems: %d held, shards %d%s", #gems, result.shards or 0,
			(#parts > 0 and ("  -  " .. table.concat(parts, ", ")) or ""))
	end

	slot(panel, 40, "CARDS", "Your girls, their bond and their pages", function()
		local f = _G.HG_openCards
		if f then
			f()
		end
	end)
	slot(panel, 104, "TOOLS", "Put a tool in the hand: pickaxe, sack, lantern, spyglass, shield, bandage", function()
		local f = _G.HG_openTools
		if f then
			f()
		end
	end)
	if player.UserId == OWNER_ID then
		-- pass 127: the board slot sat on top of the tools slot, so one of the two was unreachable
		slot(panel, 168, "BOARD", "Hoverboard: equip, ride, put away", function()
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
		if catcher then
			catcher.Visible = false
		end
	end)
	catcher.Activated:Connect(function()
		panel.Visible = false
		catcher.Visible = false
	end)
	refreshGems = readGems
	readGems()
end

-- the panel is built once at start and hides, so a test can show it without a synthetic click.
-- Pass 138: open() itself leaves the panel hidden at boot; this second hide is belt and braces.
open()
panel.Visible = false
if catcher then
	catcher.Visible = false
end

_G.HG_openBag = open

local bagButton = snipe:FindFirstChild("BAG", true)
if bagButton and bagButton:IsA("TextButton") then
	bagButton.Activated:Connect(open)
	print(string.format("[Bag] ready: CARDS slot for everyone, BOARD slot only for %d", OWNER_ID))
end

return "BagClient ready"
