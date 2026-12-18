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
--   * the bag names no gem: the GEMS panel owns the shards, the fragments and the full gems;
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
if not snipe or not snipe:IsA("GuiObject") then
	return "BagClient: no SnipeHud"
end

-- the panel is min(340, screen - 24) wide and 260 px tall, both close buttons are 100 x 26 at 6 px inside a
-- corner, and every row is 52 px tall (44 px is the floor), all from the owner's word of 13 Dec 2026 and
-- docs/CARD-UI-SPEC.md. It fits the screen: 340 px on a normal phone, 296 px at 320 px.

local field = script.Parent.Parent:FindFirstChild("FieldBag")
if field then require(field).bind(snipe) return end

local PANEL_H = 260
local PANEL_W = HudLayout.BAG_MAX

local function finiteNumber(value, fallback)
	if type(value) == "number" and value == value and value ~= math.huge and value ~= -math.huge then
		return value
	end
	return fallback
end

local panel = nil
local catcher = nil -- pass 138: the full-screen button behind the panel that closes it on an outside tap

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
	local screen = math.max(finiteNumber(viewport.X, 360), finiteNumber(snipe.AbsoluteSize.X, 0))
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
	-- Pass 138: the panel is built hidden, so the bag is never on screen at load;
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
local boundCamera = nil
local bagViewportConn = nil
local function bindCamera()
	local camera = workspace.CurrentCamera
	if camera == boundCamera then
		return
	end
	if bagViewportConn then
		bagViewportConn:Disconnect()
		bagViewportConn = nil
	end
	boundCamera = camera
	if camera then
		bagViewportConn = camera:GetPropertyChangedSignal("ViewportSize"):Connect(fitWidth)
	end
	fitWidth()
end
workspace:GetPropertyChangedSignal("CurrentCamera"):Connect(bindCamera)
bindCamera()


return "BagClient ready"



