--!nonstrict
-- StarterPlayerScripts/BetaClient/BagClient
-- Pass 90: the bag is where the cards and the owner's hoverboard live now. No button sits on the game view
-- except the bottom row, and the board slot exists only for UserId 12141030203.
--
-- Pass 143, to the owner's word and docs/CARD-UI-SPEC.md:
--   * the panel is 340 px wide and keeps that width on a 320 px screen, so it hangs 10 px off each side.
--     There is no UIScale: the owner's number is the width at 320 px;
--   * both close buttons - one at the top, one at the bottom - are 100 x 26, 6 px inside the panel edge;
--   * an item name is 16 px BuilderSansBold and its count 12 px BuilderSans under it;
--   * the gems line is 12 px and sits clear of both close buttons;
--   * four ways out: a close button, a tap outside, Escape, and the bag key again;
--   * the panel is built hidden and only the bag key shows it.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local UserInputService = game:GetService("UserInputService")

local player = Players.LocalPlayer
local gui = player:WaitForChild("PlayerGui")
local OWNER_ID = 12141030203
local HudLayout = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("HudLayout"))
local CloseButton = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("CloseButton"))

local snipe = gui:WaitForChild("SnipeHud", 30)
if not snipe then
	return "BagClient: no SnipeHud"
end

-- the panel is min(340, screen - 24) wide and 260 px tall, both close buttons are 100 x 26 at 6 px inside a
-- corner, and every row is 52 px tall (44 px is the floor), all from the owner's word of 13 Dec 2026 and
-- docs/CARD-UI-SPEC.md. It fits the screen: 340 px on a normal phone, 296 px at 320 px.

local PANEL_H = 260
local PANEL_W = HudLayout.BAG_MAX

local panel = nil
local catcher = nil -- pass 138: the full-screen button behind the panel that closes it on an outside tap
local refreshGems = nil -- set when the panel is built, called on every open so the list is never stale

local function slot(parent, y, label, note, action)
	local b = Instance.new("TextButton")
	b.Name = label
	b.Position = UDim2.fromOffset(12, y)
	b.Size = UDim2.new(1, -24, 0, 52)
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
	-- the item name: 16 px BuilderSansBold, one line
	local t = Instance.new("TextLabel")
	t.BackgroundTransparency = 1
	t.Position = UDim2.fromOffset(12, 6)
	t.Size = UDim2.new(1, -24, 0, 22)
	t.Font = Enum.Font.BuilderSansBold
	t.TextSize = 16
	t.TextScaled = false
	t.TextTruncate = Enum.TextTruncate.AtEnd
	t.TextXAlignment = Enum.TextXAlignment.Left
	t.TextYAlignment = Enum.TextYAlignment.Center
	t.TextColor3 = Color3.fromRGB(245, 241, 230)
	t.Text = label
	t.Parent = b
	-- its count or note: 12 px BuilderSans, one line under the name
	local n = Instance.new("TextLabel")
	n.BackgroundTransparency = 1
	n.Position = UDim2.fromOffset(12, 28)
	n.Size = UDim2.new(1, -24, 0, 18)
	n.Font = Enum.Font.BuilderSans
	n.TextSize = 12
	n.TextScaled = false
	n.TextTruncate = Enum.TextTruncate.AtEnd
	n.TextXAlignment = Enum.TextXAlignment.Left
	n.TextYAlignment = Enum.TextYAlignment.Center
	n.TextColor3 = Color3.fromRGB(206, 198, 186)
	n.Text = note
	n.Parent = b
	b.Activated:Connect(action)
	return b
end

-- Pass 144: the bag fits the screen. 340 px is the ceiling; 12 px on each side is kept, so a 320 px
-- screen gets 296 px. The two close buttons are positioned from the panel's right edge, so they follow.
local function fitWidth()
	if not panel then
		return PANEL_W
	end
	local camera = workspace.CurrentCamera
	local viewport = camera and camera.ViewportSize or Vector2.new(360, 640)
	-- Pass 144: at boot the camera can still report a tiny viewport, and the bag was built 112 px wide.
	-- The gui's own width is the real screen, so take the larger of the two.
	local screen = math.max(viewport.X, snipe.AbsoluteSize.X or 0)
	PANEL_W = HudLayout.bagWidth(screen)
	panel.Size = UDim2.fromOffset(PANEL_W, PANEL_H)
	return PANEL_W
end

local function closeBag()
	if panel then
		panel.Visible = false
	end
	if catcher then
		catcher.Visible = false
	end
	_G.HG_bagOpen = false
end

local function open()
	if panel then
		fitWidth()
		panel.Visible = true
		if catcher then
			catcher.Visible = true
		end
		if refreshGems then
			refreshGems()
		end
		_G.HG_bagOpen = true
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
	panel.Size = UDim2.fromOffset(PANEL_W, PANEL_H)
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
	fitWidth()

	local title = Instance.new("TextLabel")
	title.BackgroundTransparency = 1
	title.Position = UDim2.fromOffset(14, 8)
	title.Size = UDim2.new(1, -160, 0, 24)
	title.Font = Enum.Font.BuilderSansBold
	title.TextSize = 16
	title.TextScaled = false
	title.TextXAlignment = Enum.TextXAlignment.Left
	title.TextColor3 = Color3.fromRGB(245, 241, 230)
	title.Text = "BAG"
	title.Parent = panel

	-- Pass 127: the bag names the gems the player really holds, from the same saved list the GEMS panel reads.
	-- 12 px, and it sits clear of the close button in the top right corner.
	local gemsLine = Instance.new("TextLabel")
	gemsLine.Name = "GemsLine"
	gemsLine.BackgroundTransparency = 1
	gemsLine.Position = UDim2.fromOffset(14, 208)
	gemsLine.Size = UDim2.new(1, -28, 0, 16)
	gemsLine.Font = Enum.Font.BuilderSans
	gemsLine.TextSize = 12
	gemsLine.TextScaled = false
	gemsLine.TextTruncate = Enum.TextTruncate.AtEnd
	gemsLine.TextXAlignment = Enum.TextXAlignment.Left
	gemsLine.TextYAlignment = Enum.TextYAlignment.Center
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

	slot(panel, 44, "CARDS", "Your girls, their bond and their pages", function()
		local f = _G.HG_openCards
		if f then
			f()
		end
	end)
	slot(panel, 96, "TOOLS", "Put a tool in the hand: pickaxe, sack, lantern, spyglass, shield, bandage", function()
		local f = _G.HG_openTools
		if f then
			f()
		end
	end)
	if player.UserId == OWNER_ID then
		-- pass 127: the board slot sat on top of the tools slot, so one of the two was unreachable
		slot(panel, 148, "BOARD", "Hoverboard: equip, ride, put away", function()
			local r = ReplicatedStorage:FindFirstChild("HGBoard")
			if r then
				r:FireServer("Toggle")
			end
		end)
	end

	-- the two close buttons: 100 x 26 each, 6 px inside the panel edge, one at the top right and one at the
	-- bottom right. Both come from Shared/CloseButton, so they are the same button a player closes elsewhere.
	local close = CloseButton.make(panel)
	close.Activated:Connect(closeBag)
	local closeBottom = CloseButton.make(panel, "CloseBottom", PANEL_H - CloseButton.INSET - CloseButton.H)
	closeBottom.Activated:Connect(closeBag)
	catcher.Activated:Connect(closeBag)

	-- Escape closes the bag too, and the bag key is the only thing that opens it
	UserInputService.InputBegan:Connect(function(input, processed)
		if processed then
			return
		end
		if input.KeyCode == Enum.KeyCode.Escape and panel and panel.Visible then
			closeBag()
		end
	end)

	refreshGems = readGems
	readGems()
end

-- the panel is built once at start and hides, so a test can show it without a synthetic click.
-- Pass 138: open() itself leaves the panel hidden at boot; this second hide is belt and braces.
open()
closeBag()

local function toggle()
	if panel and panel.Visible then
		closeBag()
	else
		open()
	end
end

_G.HG_openBag = toggle

-- a rotated screen or a window resize re-measures the width while the bag is open
workspace.CurrentCamera:GetPropertyChangedSignal("ViewportSize"):Connect(function()
	fitWidth()
end)

local bagButton = snipe:FindFirstChild("BAG", true)
if bagButton and bagButton:IsA("TextButton") then
	-- the bag key opens the bag and closes it again: the fourth way out
	bagButton.Activated:Connect(function()
		if panel and panel.Visible then
			closeBag()
		else
			open()
		end
	end)
	print(string.format("[Bag] ready: CARDS slot for everyone, BOARD slot only for %d", OWNER_ID))
end

return "BagClient ready"
