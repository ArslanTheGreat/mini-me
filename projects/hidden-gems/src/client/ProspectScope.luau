--!strict
-- A prospecting scope, in the spirit of a sniping lane: hold the right mouse button
-- (or tap SCOPE) to zoom the lens, put the reticle on a vein, and read its distance,
-- range status and the table's Legendary odds before you swing.
--
-- Client-local and read-only. It never fires a remote, never damages a vein and never
-- changes a roll; the server still decides every hit.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local SoundService = game:GetService("SoundService")
local UserInputService = game:GetService("UserInputService")

local Shared = ReplicatedStorage:WaitForChild("Shared") :: Folder
local Configs = require(Shared:WaitForChild("Configs"))
local Mining = require(Shared:WaitForChild("Mining"))
local Showcase = require(Shared:WaitForChild("Showcase"))

local player = Players.LocalPlayer
local playerGui = player:WaitForChild("PlayerGui")

local ProspectScope = {}

local started = false
local scoped = false
local zoomLevel = 50
local gui: ScreenGui? = nil
local ringStroke: UIStroke? = nil
local zoomLabel: TextLabel? = nil
local topBanner: TextLabel? = nil
local targetName: TextLabel? = nil
local statusLabel: TextLabel? = nil
local oddsLabel: TextLabel? = nil
local hintLabel: TextLabel? = nil
local highlight: Highlight? = nil
local highlightModel: Instance? = nil
local buttonGui: ScreenGui? = nil

local scanAccumulator = 0
local connections: { RBXScriptConnection } = {}
local actionZoom: ((number?) -> ())? = nil

local INK = Color3.fromRGB(8, 10, 18)
local WHITE = Color3.fromRGB(242, 248, 252)
local MUTED = Color3.fromRGB(176, 194, 210)
local RED = Color3.fromRGB(255, 96, 96)
local GREEN = Color3.fromRGB(122, 245, 180)

local function rgb(values: { number }): Color3
	return Color3.fromRGB(values[1], values[2], values[3])
end

local function connect(signal: RBXScriptSignal, handler: (...any) -> ()): ()
	table.insert(connections, signal:Connect(handler))
end

local function vein_of(part: Instance?): Model?
	local node: Instance? = part
	while node and node ~= workspace do
		if node:IsA("Model") and node.Name == "CrystalVein" then
			return node
		end
		node = node.Parent
	end
	return nil
end

local function core_of(vein: Model): BasePart?
	local core = vein:FindFirstChild("Core")
	if core and core:IsA("BasePart") then
		return core
	end
	return vein:FindFirstChildWhichIsA("BasePart")
end

local function accent(): Color3
	local zone = player:GetAttribute("Territory")
	local key = if type(zone) == "string" then zone else "quarry"
	return rgb(Showcase.zone(key).accent)
end

local function set_visible(visible: boolean): ()
	if gui then
		gui.Enabled = visible
	end
	if not visible and highlight then
		highlight.Enabled = false
	end
end

local function release_highlight(): ()
	if highlight then
		highlight:Destroy()
		highlight = nil
	end
	highlightModel = nil
end

local function modal_open(): boolean
	local guide = playerGui:FindFirstChild("HiddenGemsFieldGuide")
	local guideShown = guide and (not guide:IsA("ScreenGui") or guide.Enabled)
	if guideShown and guide:GetAttribute("GuideOpen") == true then
		return true
	end
	local deck = playerGui:FindFirstChild("HiddenGemsDeck")
	local deckShown = deck and (not deck:IsA("ScreenGui") or deck.Enabled)
	local deckModal = if deckShown then deck:FindFirstChild("DeckModal", true) else nil
	if deckModal and deckModal:IsA("GuiObject") and deckModal.Visible then
		return true
	end
	local hud = playerGui:FindFirstChild("HiddenGemsHUD")
	local muse = hud and hud:FindFirstChild("MuseGallery", true)
	if muse and muse:IsA("GuiObject") and muse.Visible then
		return true
	end
	return false
end

local function scope_wants_release(): boolean
	return playerGui:FindFirstChild("HiddenGemsStart") ~= nil
		or player:GetAttribute("CutsceneActive") == true
		or player:GetAttribute("RevealActive") == true
		or modal_open()
end

local function apply_zoom(fov: number?): ()
	if actionZoom then
		actionZoom(fov)
	else
		local camera = workspace.CurrentCamera
		if camera then
			camera.FieldOfView = fov or 70
		end
	end
end

local function set_target(vein: Model?, core: BasePart?): ()
	if not scoped then
		return
	end
	local color = accent()
	if not vein or not core then
		if highlight then
			highlight.Enabled = false
		end
		highlightModel = nil
		if topBanner then
			topBanner.Text = "AIM AT A VEIN"
			topBanner.TextColor3 = MUTED
		end
		if ringStroke then
			ringStroke.Color = WHITE
		end
		if targetName then
			targetName.Text = "NO TARGET"
			targetName.TextColor3 = MUTED
		end
		if statusLabel then
			statusLabel.Text = "HOLD RIGHT MOUSE TO PROSPECT · DRAG TO LOOK AROUND"
			statusLabel.TextColor3 = MUTED
		end
		if oddsLabel then
			oddsLabel.Text = ""
		end
		return
	end
	if highlightModel ~= vein then
		release_highlight()
		local box = Instance.new("Highlight")
		box.Name = "ProspectHighlight"
		box.Adornee = vein
		box.FillColor = color
		box.FillTransparency = 0.72
		box.OutlineColor = WHITE
		box.OutlineTransparency = 0.15
		box.DepthMode = Enum.HighlightDepthMode.AlwaysOnTop
		box.Parent = workspace
		highlight = box
		highlightModel = vein
	end
	if highlight then
		highlight.Enabled = true
		highlight.FillColor = color
	end

	local character = player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	local origin = if root and root:IsA("BasePart") then root.Position else (workspace.CurrentCamera and workspace.CurrentCamera.CFrame.Position)
	local distance = if origin and core then (core.Position - origin).Magnitude else 0
	local reach = Configs.mineRange
	local inRange = distance <= reach
	local island = vein:GetAttribute("TerritoryId")
	if topBanner then
		topBanner.Text = if inRange then "STRIKE A VEIN!" else "TOO FAR"
		topBanner.TextColor3 = if inRange then GREEN else RED
	end
	if ringStroke then
		ringStroke.Color = if inRange then GREEN else RED
	end
	if targetName then
		targetName.Text = string.upper(string.format("%s VEIN", tostring(island or "unknown")))
		targetName.TextColor3 = WHITE
	end
	if statusLabel then
		statusLabel.Text = string.format("%s  ·  %.0fm / %dm", if inRange then "IN RANGE" else "OUT OF REACH", distance, reach)
		statusLabel.TextColor3 = if inRange then GREEN else RED
	end
	if oddsLabel then
		local index = player:GetAttribute("DepthTier")
		local deep = Showcase.deep_tier(if typeof(index) == "number" then index else nil)
		local weights = Mining.weights(deep)
		local luck = player:GetAttribute("LuckBonus")
		local safeLuck = if typeof(luck) == "number" then luck else 1
		oddsLabel.Text = "LEGENDARY  " .. Showcase.format_odds(Showcase.one_in("Legendary", weights, safeLuck))
		oddsLabel.TextColor3 = color
	end
end

local function scan(): ()
	local camera = workspace.CurrentCamera
	if not camera or not scoped then
		return
	end
	local character = player.Character
	local params = RaycastParams.new()
	params.FilterType = Enum.RaycastFilterType.Exclude
	params.FilterDescendantsInstances = if character then { character } else {}
	params.IgnoreWater = true
	-- The ray starts at the character's eye, not at the lens: in third person the lens sits
	-- behind the player, and a ray from there would hit whatever is behind the shoulder.
	local root = character and character:FindFirstChild("HumanoidRootPart")
	local origin = if root and root:IsA("BasePart") then root.Position + Vector3.new(0, 1.5, 0) else camera.CFrame.Position
	local result = workspace:Raycast(origin, camera.CFrame.LookVector * 260, params)
	local vein = if result then vein_of(result.Instance) else nil
	set_target(vein, if vein then core_of(vein) else nil)
end

local function open_scope(): ()
	if scoped or scope_wants_release() then
		return
	end
	scoped = true
	zoomLevel = 58
	-- The optic narrows the lens a little and shows the vein readout, but the player stays
	-- behind the character: holding right mouse orbits the view, it never takes the camera
	-- into the head. The old LockFirstPerson here was the reported bug.
	player.CameraMode = Enum.CameraMode.Classic
	if zoomLabel then
		zoomLabel.Text = "PROSPECT OPTIC  ·  58°"
	end
	set_visible(true)
	player:SetAttribute("Scoped", true)
	apply_zoom(zoomLevel)
	scan()
end

local function close_scope(): ()
	if not scoped then
		return
	end
	scoped = false
	set_visible(false)
	player:SetAttribute("Scoped", false)
	-- Leaving the optic always hands back the third-person view.
	player.CameraMode = Enum.CameraMode.Classic
	release_highlight()
	apply_zoom(nil)
end

local function toggle_scope(): ()
	if scoped then
		close_scope()
	else
		open_scope()
	end
end

local function build(): ()
	local screen = Instance.new("ScreenGui")
	screen.Name = "HiddenGemsScope"
	screen.ResetOnSpawn = false
	screen.IgnoreGuiInset = true
	screen.DisplayOrder = 50
	screen.Enabled = false
	screen.Parent = playerGui
	gui = screen

	-- The lens dims the world outside the optic so the reticle reads on a bright day
	-- and on a black cave floor alike.
	local lens = Instance.new("Frame")
	lens.Name = "Lens"
	lens.Size = UDim2.fromScale(1, 1)
	lens.BackgroundColor3 = INK
	lens.BackgroundTransparency = 0.58
	lens.BorderSizePixel = 0
	lens.ZIndex = 1
	lens.Parent = screen

	local reticleHolder = Instance.new("Frame")
	reticleHolder.AnchorPoint = Vector2.new(0.5, 0.5)
	reticleHolder.Position = UDim2.fromScale(0.5, 0.5)
	reticleHolder.Size = UDim2.fromOffset(190, 190)
	reticleHolder.BackgroundTransparency = 1
	reticleHolder.ZIndex = 5
	reticleHolder.Parent = screen

	local ring = Instance.new("Frame")
	ring.AnchorPoint = Vector2.new(0.5, 0.5)
	ring.Position = UDim2.fromScale(0.5, 0.5)
	ring.Size = UDim2.fromOffset(148, 148)
	ring.BackgroundTransparency = 1
	ring.ZIndex = 5
	ring.Parent = reticleHolder
	local ringCorner = Instance.new("UICorner")
	ringCorner.CornerRadius = UDim.new(1, 0)
	ringCorner.Parent = ring
	local stroke = Instance.new("UIStroke")
	stroke.Color = WHITE
	stroke.Thickness = 2
	stroke.Transparency = 0.05
	stroke.Parent = ring
	ringStroke = stroke

	local dot = Instance.new("Frame")
	dot.AnchorPoint = Vector2.new(0.5, 0.5)
	dot.Position = UDim2.fromScale(0.5, 0.5)
	dot.Size = UDim2.fromOffset(5, 5)
	dot.BackgroundColor3 = WHITE
	dot.BorderSizePixel = 0
	dot.ZIndex = 6
	dot.Parent = reticleHolder
	local dotCorner = Instance.new("UICorner")
	dotCorner.CornerRadius = UDim.new(1, 0)
	dotCorner.Parent = dot

	local ticks = {
		{ position = UDim2.new(0.5, 20, 0.5, 0), size = UDim2.fromOffset(44, 2), anchor = Vector2.new(0, 0.5) },
		{ position = UDim2.new(0.5, -20, 0.5, 0), size = UDim2.fromOffset(44, 2), anchor = Vector2.new(1, 0.5) },
		{ position = UDim2.new(0.5, 0, 0.5, -20), size = UDim2.fromOffset(2, 44), anchor = Vector2.new(0.5, 1) },
		{ position = UDim2.new(0.5, 0, 0.5, 20), size = UDim2.fromOffset(2, 44), anchor = Vector2.new(0.5, 0) },
	}
	for _, spec in ticks do
		local tick = Instance.new("Frame")
		tick.AnchorPoint = spec.anchor
		tick.Position = spec.position
		tick.Size = spec.size
		tick.BackgroundColor3 = WHITE
		tick.BorderSizePixel = 0
		tick.BackgroundTransparency = 0.15
		tick.ZIndex = 6
		tick.Parent = reticleHolder
	end

	-- Four corner brackets frame the optic like a lens housing.
	local corners: { Vector2 } = { Vector2.new(-1, -1), Vector2.new(1, -1), Vector2.new(-1, 1), Vector2.new(1, 1) }
	for _, corner in corners do
		for axis = 1, 2 do
			local bracket = Instance.new("Frame")
			bracket.AnchorPoint = Vector2.new((corner.X + 1) / 2, (corner.Y + 1) / 2)
			bracket.Position = UDim2.new(0.5, corner.X * 94, 0.5, corner.Y * 94)
			bracket.Size = if axis == 1 then UDim2.fromOffset(22, 2) else UDim2.fromOffset(2, 22)
			bracket.BackgroundColor3 = WHITE
			bracket.BackgroundTransparency = 0.45
			bracket.BorderSizePixel = 0
			bracket.ZIndex = 6
			bracket.Parent = reticleHolder
		end
	end

	zoomLabel = Instance.new("TextLabel")
	zoomLabel.AnchorPoint = Vector2.new(0.5, 1)
	zoomLabel.Position = UDim2.new(0.5, 0, 0.5, -86)
	zoomLabel.Size = UDim2.fromOffset(220, 14)
	zoomLabel.BackgroundTransparency = 1
	zoomLabel.Font = Enum.Font.GothamBold
	zoomLabel.Text = "PROSPECT OPTIC  ·  50°"
	zoomLabel.TextColor3 = MUTED
	zoomLabel.TextSize = 9
	zoomLabel.TextStrokeColor3 = INK
	zoomLabel.TextStrokeTransparency = 0.5
	zoomLabel.ZIndex = 6
	zoomLabel.Parent = reticleHolder

	local banner = Instance.new("TextLabel")
	banner.AnchorPoint = Vector2.new(0.5, 0)
	banner.Position = UDim2.new(0.5, 0, 0, 96)
	banner.Size = UDim2.fromOffset(420, 34)
	banner.BackgroundTransparency = 1
	banner.Font = Enum.Font.GothamBlack
	banner.Text = "AIM AT A VEIN"
	banner.TextColor3 = MUTED
	banner.TextSize = 24
	banner.TextStrokeColor3 = INK
	banner.TextStrokeTransparency = 0.4
	banner.Parent = screen
	topBanner = banner

	local panel = Instance.new("Frame")
	panel.AnchorPoint = Vector2.new(0.5, 0)
	panel.Position = UDim2.fromScale(0.5, 0.62)
	panel.Size = UDim2.fromOffset(300, 76)
	panel.BackgroundColor3 = INK
	panel.BackgroundTransparency = 0.2
	panel.BorderSizePixel = 0
	panel.Parent = screen
	local panelCorner = Instance.new("UICorner")
	panelCorner.CornerRadius = UDim.new(0, 12)
	panelCorner.Parent = panel
	local panelStroke = Instance.new("UIStroke")
	panelStroke.Color = WHITE
	panelStroke.Transparency = 0.55
	panelStroke.Thickness = 1
	panelStroke.Parent = panel

	targetName = Instance.new("TextLabel")
	targetName.Position = UDim2.fromOffset(14, 8)
	targetName.Size = UDim2.new(1, -28, 0, 18)
	targetName.BackgroundTransparency = 1
	targetName.Font = Enum.Font.GothamBold
	targetName.Text = "NO TARGET"
	targetName.TextColor3 = MUTED
	targetName.TextSize = 13
	targetName.TextXAlignment = Enum.TextXAlignment.Left
	targetName.Parent = panel

	statusLabel = Instance.new("TextLabel")
	statusLabel.Position = UDim2.fromOffset(14, 27)
	statusLabel.Size = UDim2.new(1, -28, 0, 16)
	statusLabel.BackgroundTransparency = 1
	statusLabel.Font = Enum.Font.GothamMedium
	statusLabel.Text = "HOLD RIGHT MOUSE TO PROSPECT"
	statusLabel.TextColor3 = MUTED
	statusLabel.TextSize = 11
	statusLabel.TextXAlignment = Enum.TextXAlignment.Left
	statusLabel.Parent = panel

	oddsLabel = Instance.new("TextLabel")
	oddsLabel.Position = UDim2.fromOffset(14, 47)
	oddsLabel.Size = UDim2.new(1, -28, 0, 18)
	oddsLabel.BackgroundTransparency = 1
	oddsLabel.Font = Enum.Font.GothamBold
	oddsLabel.Text = ""
	oddsLabel.TextColor3 = WHITE
	oddsLabel.TextSize = 11
	oddsLabel.TextXAlignment = Enum.TextXAlignment.Left
	oddsLabel.Parent = panel

	hintLabel = Instance.new("TextLabel")
	hintLabel.AnchorPoint = Vector2.new(0.5, 1)
	hintLabel.Position = UDim2.new(0.5, 0, 1, -22)
	hintLabel.Size = UDim2.fromOffset(420, 16)
	hintLabel.BackgroundTransparency = 1
	hintLabel.Font = Enum.Font.Gotham
	hintLabel.Text = "RIGHT MOUSE OR SCOPE TO OPEN   ·   Q / E ZOOM   ·   X CLOSE"
	hintLabel.TextColor3 = MUTED
	hintLabel.TextSize = 10
	hintLabel.TextTransparency = 0.25
	hintLabel.Parent = screen

	-- The entry point must live outside the scope screen: disabling the screen while
	-- idle would hide the only button a touch player can press to open it.
	local buttonScreen = Instance.new("ScreenGui")
	buttonScreen.Name = "HiddenGemsScopeButton"
	buttonScreen.ResetOnSpawn = false
	buttonScreen.IgnoreGuiInset = true
	buttonScreen.DisplayOrder = 50
	buttonScreen.Parent = playerGui
	buttonGui = buttonScreen

	local button = Instance.new("TextButton")
	button.Name = "ScopeButton"
	button.AnchorPoint = Vector2.new(1, 1)
	button.Position = UDim2.new(1, -18, 1, -160)
	button.Size = UDim2.fromOffset(118, 42)
	button.BackgroundColor3 = INK
	button.BackgroundTransparency = 0.15
	button.BorderSizePixel = 0
	button.Font = Enum.Font.GothamBold
	button.Text = "SCOPE"
	button.TextColor3 = WHITE
	button.TextSize = 13
	button.Parent = screen
	local buttonCorner = Instance.new("UICorner")
	buttonCorner.CornerRadius = UDim.new(0, 12)
	buttonCorner.Parent = button
	local buttonStroke = Instance.new("UIStroke")
	buttonStroke.Color = WHITE
	buttonStroke.Transparency = 0.5
	buttonStroke.Parent = button
	button.Parent = buttonScreen
	button.Activated:Connect(toggle_scope)
end

function ProspectScope.start(actionCameraZoom: (number?) -> ()): ()
	if started then
		return
	end
	started = true
	actionZoom = actionCameraZoom
	build()

	-- The SCOPE button sits on its own layer, so keep it off the start page and out of
	-- cinematics and reveals until the player is back in control.
	task.spawn(function()
		while buttonGui and buttonGui.Parent do
			local blocked = playerGui:FindFirstChild("HiddenGemsStart") ~= nil
				or player:GetAttribute("CutsceneActive") == true
				or player:GetAttribute("RevealActive") == true
				or modal_open()
			buttonGui.Enabled = not blocked
			task.wait(0.4)
		end
	end)

	connect(UserInputService.InputBegan, function(input, processed)
		if processed then
			return
		end
		if input.UserInputType == Enum.UserInputType.MouseButton2 then
			open_scope()
		elseif scoped and input.KeyCode == Enum.KeyCode.X then
			close_scope()
		elseif scoped and input.KeyCode == Enum.KeyCode.Q then
			zoomLevel = math.clamp(zoomLevel - 5, 28, 60)
			apply_zoom(zoomLevel)
			if zoomLabel then
				zoomLabel.Text = string.format("PROSPECT OPTIC  ·  %d°", zoomLevel)
			end
		elseif scoped and input.KeyCode == Enum.KeyCode.E then
			zoomLevel = math.clamp(zoomLevel + 5, 28, 60)
			apply_zoom(zoomLevel)
			if zoomLabel then
				zoomLabel.Text = string.format("PROSPECT OPTIC  ·  %d°", zoomLevel)
			end
		end
	end)
	connect(UserInputService.InputEnded, function(input)
		if input.UserInputType == Enum.UserInputType.MouseButton2 then
			close_scope()
		end
	end)
	connect(player:GetAttributeChangedSignal("CutsceneActive"), function()
		if player:GetAttribute("CutsceneActive") == true then
			close_scope()
		end
	end)
	connect(player:GetAttributeChangedSignal("RevealActive"), function()
		if player:GetAttribute("RevealActive") == true then
			close_scope()
		end
	end)
	connect(RunService.Heartbeat, function(delta)
		if not scoped then
			return
		end
		if scope_wants_release() then
			close_scope()
			return
		end
		scanAccumulator += delta
		if scanAccumulator >= 0.12 then
			scanAccumulator = 0
			scan()
		end
	end)
	connect(player.CharacterAdded, function()
		close_scope()
	end)
	connect(UserInputService.WindowFocusReleased, function()
		close_scope()
	end)
end

function ProspectScope.stop(): ()
	started = false
	close_scope()
	for _, connection in connections do
		connection:Disconnect()
	end
	connections = {}
	if gui then
		gui:Destroy()
		gui = nil
	end
	if buttonGui then
		buttonGui:Destroy()
		buttonGui = nil
	end
end

return ProspectScope
