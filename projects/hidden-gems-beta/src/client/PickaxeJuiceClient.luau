--!nonstrict
-- StarterPlayerScripts/BetaClient/PickaxeJuiceClient
-- Pass 160: the pickaxe's look and its hit juice. Client side only: this file never writes a gameplay value.
--
-- WHAT IT DRAWS
--   1. A slash trail on the pickaxe head, on for frames 0 to 12 of the 33-frame swing and off after that.
--   2. A tier look: the trail colour and width, the trail lifespan, and a faint aura on the handle in hand.
--   3. On every valid node hit: a flash on the node, a burst of chips, a hit sound with a small pitch spread,
--      and a camera shake that is bigger for the heavy slam than for the light sweep.
--   4. A floating hit number at the node, a critical callout when the blow takes two points, and a banner when
--      a rare core drops. The banner reads the core the drop event already made; it never rolls again.
--
-- WHAT IT DOES NOT DO
--   No damage, no Shards, no hits, no seam attribute. The server owns all of that. Every effect is behind
--   `PickaxeJuice.CONFIG`, so `enabled = false` stops the whole pass with no other edit.
--
-- THE SWING IS NOT TOUCHED
--   `PickaxeSwing.play` is wrapped, not edited: the wrapper calls the real function and then opens the trail
--   window. If the studio chat changes that function's signature, this wrapper still calls through.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local TweenService = game:GetService("TweenService")

local player = Players.LocalPlayer
local playerGui = player:WaitForChild("PlayerGui")

local Shared = ReplicatedStorage:WaitForChild("Shared")
local Juice = require(Shared:WaitForChild("PickaxeJuice"))
local PickaxeSwing = require(Shared:WaitForChild("PickaxeSwing"))

local CONFIG = Juice.CONFIG

local gui = Instance.new("ScreenGui")
gui.Name = "HG_Juice"
gui.ResetOnSpawn = false
gui.IgnoreGuiInset = true
gui.DisplayOrder = 8
gui.Parent = playerGui

-- one folder for every part this file makes, so cleanup is one destroy
local function fxFolder(): Folder
	local folder = workspace:FindFirstChild("HG_Juice")
	if not folder then
		folder = Instance.new("Folder")
		folder.Name = "HG_Juice"
		folder.Parent = workspace
	end
	return folder
end

local state = {
	character = nil,
	tool = nil,
	trail = nil,
	aura = nil,
	-- two lists on purpose: the character's own connections close on unequip and on death, and the two
	-- remote connections live as long as the player does. One list closed both, and a respawn then left the
	-- hit event unplugged.
	characterConnections = {},
	remoteConnections = {},
	swingToken = 0,
	shakeToken = 0,
}

local function close(list)
	for _, connection in ipairs(list) do
		pcall(function()
			connection:Disconnect()
		end)
	end
	for index = #list, 1, -1 do
		table.remove(list, index)
	end
end

local function disconnectAll()
	close(state.characterConnections)
end

local function keep(connection)
	table.insert(state.characterConnections, connection)
	return connection
end

local function keepRemote(connection)
	table.insert(state.remoteConnections, connection)
	return connection
end

local function clearLook()
	if state.trail then
		state.trail:Destroy()
		state.trail = nil
	end
	if state.aura then
		state.aura:Destroy()
		state.aura = nil
	end
	local folder = workspace:FindFirstChild("HG_Juice")
	if folder then
		folder:Destroy()
	end
end

-- ---------------------------------------------------------------- the tier look

local function profileNow()
	return Juice.profile(player:GetAttribute("BETA_Pick"))
end

-- The trail is a ribbon between two attachments on the head end of the handle. The head is at the handle's
-- -X (measured in Pickaxe.luau), and the head span runs along Z, so the two points sit across Z.
local function buildTrail(tool, profile)
	local handle = tool:FindFirstChild("Handle")
	if not handle or not handle:IsA("BasePart") then
		return nil
	end
	local size = handle.Size
	-- the two points sit just outside the head's tips, so the ribbon is not buried inside the mesh
	local a0 = Instance.new("Attachment")
	a0.Name = "HG_TrailA"
	a0.Position = Vector3.new(-0.52 * size.X, 0, 0.56 * size.Z)
	a0.Parent = handle
	local a1 = Instance.new("Attachment")
	a1.Name = "HG_TrailB"
	a1.Position = Vector3.new(-0.52 * size.X, 0, -0.56 * size.Z)
	a1.Parent = handle

	local trail = Instance.new("Trail")
	trail.Name = "HG_Slash"
	trail.Attachment0 = a0
	trail.Attachment1 = a1
	trail.Texture = ""
	trail.Color = ColorSequence.new(profile.glow)
	trail.LightEmission = 1
	trail.FaceCamera = true
	trail.Lifetime = profile.trailLife
	trail.MinLength = 0.1
	trail.WidthScale = NumberSequence.new({
		NumberSequenceKeypoint.new(0, profile.trailWidth),
		NumberSequenceKeypoint.new(1, 0.15),
	})
	trail.Transparency = NumberSequence.new({
		NumberSequenceKeypoint.new(0, 0.1),
		NumberSequenceKeypoint.new(1, 1),
	})
	trail.Enabled = false
	trail.Parent = handle
	return trail
end

-- a faint aura in hand: one light, no mesh, no part
local function buildAura(tool, profile)
	local handle = tool:FindFirstChild("Handle")
	if not handle or not handle:IsA("BasePart") then
		return nil
	end
	local light = Instance.new("PointLight")
	light.Name = "HG_Aura"
	light.Color = profile.glow
	light.Brightness = profile.aura
	light.Range = 6
	light.Shadows = false
	light.Parent = handle
	return light
end

local function openTrailWindow()
	local trail = state.trail
	if not trail or not Juice.on("trail") then
		return
	end
	local _, toSeconds = Juice.trailWindow()
	state.swingToken += 1
	local token = state.swingToken
	trail.Enabled = true
	-- the ribbon keeps drawing for its own lifespan after the window, which is the fade over the follow-through
	task.delay(toSeconds + trail.Lifetime, function()
		if state.swingToken == token and trail.Parent then
			trail.Enabled = false
		end
	end)
end

-- ---------------------------------------------------------------- the hit

local function shake(heavy: boolean)
	if not Juice.on("shake") then
		return
	end
	local character = state.character
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	if not humanoid then
		return
	end
	local row = if heavy then CONFIG.shakeHeavy else CONFIG.shakeLight
	state.shakeToken += 1
	local token = state.shakeToken
	task.spawn(function()
		local started = os.clock()
		while os.clock() - started < row.seconds do
			if state.shakeToken ~= token or not humanoid.Parent then
				break
			end
			local k = 1 - (os.clock() - started) / row.seconds
			local a = row.amplitude * k
			humanoid.CameraOffset = Vector3.new(math.random(-100, 100) / 100 * a, math.random(-100, 100) / 100 * a, 0)
			RunService.RenderStepped:Wait()
		end
		if humanoid.Parent then
			humanoid.CameraOffset = Vector3.zero
		end
	end)
end

local function flash(at: Vector3, colour: Color3)
	if not Juice.on("flash") then
		return
	end
	local ball = Instance.new("Part")
	ball.Name = "HG_HitFlash"
	ball.Shape = Enum.PartType.Ball
	ball.Size = Vector3.new(CONFIG.flashSize, CONFIG.flashSize, CONFIG.flashSize)
	ball.CFrame = CFrame.new(at)
	ball.Color = colour
	ball.Material = Enum.Material.Neon
	ball.Transparency = 0.15
	ball.Anchored = true
	ball.CanCollide = false
	ball.CanQuery = false
	ball.CanTouch = false
	ball.CastShadow = false
	ball.Parent = fxFolder()
	TweenService:Create(ball, TweenInfo.new(CONFIG.flashSeconds, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), {
		Transparency = 1,
		Size = Vector3.new(CONFIG.flashSize * 1.9, CONFIG.flashSize * 1.9, CONFIG.flashSize * 1.9),
	}):Play()
	task.delay(CONFIG.flashSeconds + 0.05, function()
		if ball.Parent then
			ball:Destroy()
		end
	end)
end

local function chips(at: Vector3, colour: Color3)
	if not Juice.on("chips") then
		return
	end
	local folder = fxFolder()
	for i = 1, CONFIG.chipCount do
		local chip = Instance.new("Part")
		chip.Name = "HG_Chip"
		chip.Size = Vector3.new(0.16, 0.16, 0.16) * (0.7 + i * 0.1)
		chip.CFrame = CFrame.new(at + Vector3.new(math.random(-10, 10) / 20, math.random(-10, 10) / 20, math.random(-10, 10) / 20))
		chip.Color = colour
		chip.Material = Enum.Material.SmoothPlastic
		chip.Anchored = true
		chip.CanCollide = false
		chip.CanQuery = false
		chip.CanTouch = false
		chip.CastShadow = false
		chip.Parent = folder
		local away = Vector3.new(math.random(-10, 10) / 10, math.random(2, 10) / 10, math.random(-10, 10) / 10)
		TweenService:Create(chip, TweenInfo.new(CONFIG.chipSeconds, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), {
			CFrame = chip.CFrame * CFrame.new(away * 1.6),
			Transparency = 1,
		}):Play()
		task.delay(CONFIG.chipSeconds + 0.05, function()
			if chip.Parent then
				chip:Destroy()
			end
		end)
	end
end

local function hitSound()
	if not Juice.on("sound") then
		return
	end
	local character = state.character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	if not root then
		return
	end
	local sound = Instance.new("Sound")
	sound.Name = "HG_HitTick"
	sound.SoundId = CONFIG.soundId
	sound.Volume = CONFIG.soundVolume
	sound.PlaybackSpeed = Juice.pitch()
	sound.RollOffMaxDistance = 60
	sound.Parent = root
	sound:Play()
	task.delay(1.2, function()
		if sound.Parent then
			sound:Destroy()
		end
	end)
end

-- the seam a hit landed on, so the number can read the server's own hit count
local function seamNear(at: Vector3)
	local folders = {}
	local beta = workspace:FindFirstChild("BETA_Nodes")
	if beta then
		table.insert(folders, beta)
	end
	for _, child in ipairs(workspace:GetChildren()) do
		if child:IsA("Folder") and string.sub(child.Name, 1, 7) == "HG_Ore_" then
			table.insert(folders, child)
		end
	end
	local best, bestDistance = nil, 8
	for _, folder in ipairs(folders) do
		for _, model in ipairs(folder:GetChildren()) do
			if model:IsA("Model") and not model:GetAttribute("Spent") then
				local distance = (model:GetPivot().Position - at).Magnitude
				if distance < bestDistance then
					best, bestDistance = model, distance
				end
			end
		end
	end
	return best
end

local function floatNumber(at: Vector3, points: number, critical: boolean)
	if not Juice.on("numbers") then
		return
	end
	local host = Instance.new("Part")
	host.Name = "HG_HitNumber"
	host.Size = Vector3.new(0.2, 0.2, 0.2)
	host.Transparency = 1
	host.Anchored = true
	host.CanCollide = false
	host.CanQuery = false
	host.CanTouch = false
	host.CastShadow = false
	host.CFrame = CFrame.new(at)
	host.Parent = fxFolder()

	local billboard = Instance.new("BillboardGui")
	billboard.Name = "HG_Number"
	billboard.Size = UDim2.fromOffset(120, 60)
	billboard.AlwaysOnTop = true
	billboard.Adornee = host
	billboard.Parent = host

	local label = Instance.new("TextLabel")
	label.Size = UDim2.fromScale(1, 1)
	label.BackgroundTransparency = 1
	label.Font = Enum.Font.GothamBlack
	label.TextSize = if critical then CONFIG.criticalSize else CONFIG.numberSize
	label.TextColor3 = if critical then CONFIG.criticalColour else Color3.fromRGB(246, 240, 230)
	label.TextStrokeTransparency = 0.35
	label.Text = if critical then "CRITICAL " .. tostring(points) else tostring(points)
	label.Parent = billboard

	TweenService:Create(host, TweenInfo.new(CONFIG.numberSeconds, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), {
		CFrame = host.CFrame * CFrame.new(0, CONFIG.numberRise, 0),
	}):Play()
	TweenService:Create(label, TweenInfo.new(CONFIG.numberSeconds, Enum.EasingStyle.Quad, Enum.EasingDirection.In), {
		TextTransparency = 1,
		TextStrokeTransparency = 1,
	}):Play()
	task.delay(CONFIG.numberSeconds + 0.1, function()
		if host.Parent then
			host:Destroy()
		end
	end)
end

-- ---------------------------------------------------------------- the rare banner

local banner = Instance.new("TextLabel")
banner.Name = "HG_RareBanner"
banner.AnchorPoint = Vector2.new(0.5, 0)
banner.Position = UDim2.new(0.5, 0, 0, 96)
banner.Size = UDim2.fromOffset(520, 54)
banner.BackgroundColor3 = Color3.fromRGB(24, 20, 26)
banner.BackgroundTransparency = 0.12
banner.BorderSizePixel = 0
banner.Font = Enum.Font.GothamBlack
banner.TextSize = 22
banner.TextColor3 = CONFIG.criticalColour
banner.Text = ""
banner.Visible = false
banner.Parent = gui
local bannerCorner = Instance.new("UICorner")
bannerCorner.CornerRadius = UDim.new(0, 10)
bannerCorner.Parent = banner

local function showBanner(text: string)
	banner.Text = text
	banner.Visible = true
	banner.TextTransparency = 1
	banner.BackgroundTransparency = 1
	TweenService:Create(banner, TweenInfo.new(0.18), { TextTransparency = 0, BackgroundTransparency = 0.12 }):Play()
	task.delay(CONFIG.bannerSeconds, function()
		TweenService:Create(banner, TweenInfo.new(0.3), { TextTransparency = 1, BackgroundTransparency = 1 }):Play()
		task.delay(0.35, function()
			banner.Visible = false
		end)
	end)
end

local function coreNear(at: Vector3)
	local best, bestDistance = nil, 6
	for _, child in ipairs(workspace:GetDescendants()) do
		if child.Name == "GemCore" and child:IsA("BasePart") then
			local distance = (child.Position - at).Magnitude
			if distance < bestDistance then
				best, bestDistance = child, distance
			end
		end
	end
	return best
end

-- The banner fires from the drop event the place already sends (`CorePop`), and reads the grade the core
-- already carries. There is no second roll here: no grade is made, only read.
local function onCorePop(at, _rank)
	if not Juice.on("banner") then
		return
	end
	local core = coreNear(at)
	if not core then
		-- the part can replicate a frame after the event; the same event is read again, nothing is rolled
		task.delay(0.2, function()
			local late = coreNear(at)
			if late then
				onCorePop(at, _rank)
			end
		end)
		return
	end
	local grade = core:GetAttribute("Grade")
	if not Juice.isRare(grade) then
		return
	end
	local name = core:GetAttribute("GradeName")
	showBanner(string.format("RARE ORE  ·  GRADE %s", tostring(name or grade)))
end

-- ---------------------------------------------------------------- the hit event

local function onImpact(at, _tier, trailColour, breaking)
	if not CONFIG.enabled then
		return
	end
	local colour = if typeof(trailColour) == "Color3" then trailColour else profileNow().glow
	flash(at, colour)
	chips(at, colour)
	hitSound()
	shake(breaking == true)
	local seam = seamNear(at)
	local hits = seam and seam:GetAttribute("MineStr")
	local points = Juice.hitPoints(player:GetAttribute("BETA_Pick"), hits)
	floatNumber(at, points, points >= 2)
end

-- ---------------------------------------------------------------- equip, unequip, death

local function bindTool(tool)
	if not tool:IsA("Tool") or tool:GetAttribute("ToolId") ~= "pickaxe" then
		return
	end
	state.tool = tool
	local profile = profileNow()
	state.trail = buildTrail(tool, profile)
	state.aura = if Juice.on("aura") then buildAura(tool, profile) else nil
	print(string.format("[Juice] %s in hand: trail %s, aura %s, glow %d,%d,%d, width %.2f, life %.2f",
		tool.Name,
		if state.trail then "on" else "none",
		if state.aura then string.format("%.2f", state.aura.Brightness) else "none",
		math.floor(profile.glow.R * 255), math.floor(profile.glow.G * 255), math.floor(profile.glow.B * 255),
		profile.trailWidth, profile.trailLife))
end

local function releaseTool()
	state.swingToken += 1
	state.shakeToken += 1
	if state.trail then
		state.trail.Enabled = false
		state.trail:Destroy()
		state.trail = nil
	end
	if state.aura then
		state.aura:Destroy()
		state.aura = nil
	end
	state.tool = nil
end

local function watchCharacter(character)
	state.character = character
	local humanoid = character:FindFirstChildOfClass("Humanoid")
	if humanoid then
		keep(humanoid.Died:Connect(function()
			releaseTool()
			disconnectAll()
			clearLook()
			print("[Juice] died: every connection closed, trail and aura gone")
		end))
	end
	keep(character.ChildAdded:Connect(function(child)
		if child:IsA("Tool") then
			task.defer(function()
				if state.tool ~= child then
					releaseTool()
					bindTool(child)
				end
			end)
		end
	end))
	keep(character.ChildRemoved:Connect(function(child)
		if child == state.tool then
			releaseTool()
			print("[Juice] pickaxe put away: trail and aura gone")
		end
	end))
	for _, child in ipairs(character:GetChildren()) do
		if child:IsA("Tool") then
			bindTool(child)
		end
	end
end

-- the swing wrapper: the real play runs first, then the trail window opens
if not PickaxeSwing.HG_JuiceWrapped then
	PickaxeSwing.HG_JuiceWrapped = true
	local play = PickaxeSwing.play
	PickaxeSwing.play = function(character, kind, onImpact)
		local length = play(character, kind, onImpact)
		if type(length) == "number" and length > 0 and state.character == character then
			openTrailWindow()
		end
		return length
	end
end

local remotes = ReplicatedStorage:WaitForChild("MineLifeRemotes", 30)
if remotes then
	local impact = remotes:WaitForChild("Impact", 20)
	if impact then
		keepRemote(impact.OnClientEvent:Connect(onImpact))
	end
	local pop = remotes:WaitForChild("CorePop", 20)
	if pop then
		keepRemote(pop.OnClientEvent:Connect(onCorePop))
	end
end

if player.Character then
	watchCharacter(player.Character)
end
player.CharacterAdded:Connect(function(character)
	releaseTool()
	clearLook()
	disconnectAll()
	task.wait(0.6)
	watchCharacter(character)
end)

-- the two remote connections are the player's, not the character's: they close when the player leaves
Players.PlayerRemoving:Connect(function(leaving)
	if leaving == player then
		close(state.remoteConnections)
	end
end)

local firstFrame, lastFrame = Juice.windowFrames()
print(string.format("[Juice] ready: %s, trail frames %d to %d of the clip, %d tier profiles",
	if CONFIG.enabled then "on" else "off", firstFrame, lastFrame, #Juice.ORDER))

return "PickaxeJuiceClient ready"
