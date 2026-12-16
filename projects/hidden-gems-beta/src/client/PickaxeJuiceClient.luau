--!nonstrict
-- StarterPlayerScripts/BetaClient/PickaxeJuiceClient
-- Pass 160: the pickaxe's look and its hit juice. Client side only: this file never writes a gameplay value.
--
-- WHAT IT DRAWS
--   1. A slash trail on the pickaxe head, on for frames 0 to 12 of the 20-frame swing and off after that.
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
local CollectionService = game:GetService("CollectionService")

local player = Players.LocalPlayer
local playerGui = player:WaitForChild("PlayerGui")

local Shared = ReplicatedStorage:WaitForChild("Shared")
local Juice = require(Shared:WaitForChild("PickaxeJuice"))
local PickaxeSwing = require(Shared:WaitForChild("PickaxeSwing"))

local CONFIG = Juice.CONFIG
local DEBUG = false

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

-- PASS 307: THE HIT PARTS ARE ONE POOL. Each hit used to make a flash, 12 chips and a hit-number host and
-- then destroy them: 14 parts on the phone per swing. Now one pool is made once in the HG_Juice folder,
-- parked out of sight below the map, and a hit only moves and colours a slot. Size: the fastest pick swings
-- every 0.70 s (PickaxeLadder.GAP_MIN); the flash lives 0.23 s and the chips 0.55 s, so one hit's flash and
-- 12 chips are enough; a number lives 0.75 s, so two number slots can overlap. `clearLook` destroys the whole
-- folder on death or respawn, so the pool is built again with the new folder; it never grows otherwise.
local PARK = CFrame.new(0, -500, 0)
local hitPool = nil

local function ensurePool()
	local folder = fxFolder()
	if hitPool and hitPool.folder == folder then
		return hitPool
	end
	local made = { folder = folder, flash = nil, chips = {}, nextChip = 0, numbers = {}, nextNumber = 0 }

	local ball = Instance.new("Part")
	ball.Name = "HG_HitFlash"
	ball.Shape = Enum.PartType.Ball
	ball.Size = Vector3.new(CONFIG.flashSize, CONFIG.flashSize, CONFIG.flashSize)
	ball.CFrame = PARK
	ball.Material = Enum.Material.Neon
	ball.Transparency = 1
	ball.Anchored = true
	ball.CanCollide = false
	ball.CanQuery = false
	ball.CanTouch = false
	ball.CastShadow = false
	ball.Parent = folder
	made.flash = { part = ball, token = 0, tween = nil }

	for _ = 1, CONFIG.chipCount do
		local chip = Instance.new("Part")
		chip.Name = "HG_Chip"
		chip.Size = Vector3.new(0.16, 0.16, 0.16) * 0.7
		chip.CFrame = PARK
		chip.Color = Color3.new(1, 1, 1)
		chip.Material = Enum.Material.SmoothPlastic
		chip.Transparency = 1
		chip.Anchored = true
		chip.CanCollide = false
		chip.CanQuery = false
		chip.CanTouch = false
		chip.CastShadow = false
		chip.Parent = folder
		table.insert(made.chips, { part = chip, token = 0, tween = nil })
	end

	for _ = 1, 2 do
		local host = Instance.new("Part")
		host.Name = "HG_HitNumber"
		host.Size = Vector3.new(0.2, 0.2, 0.2)
		host.Transparency = 1
		host.Anchored = true
		host.CanCollide = false
		host.CanQuery = false
		host.CanTouch = false
		host.CastShadow = false
		host.CFrame = PARK
		host.Parent = folder

		local billboard = Instance.new("BillboardGui")
		billboard.Name = "HG_Number"
		billboard.Size = UDim2.fromOffset(120, 60)
		billboard.AlwaysOnTop = true
		billboard.Adornee = host
		billboard.Enabled = false
		billboard.Parent = host

		local label = Instance.new("TextLabel")
		label.Size = UDim2.fromScale(1, 1)
		label.BackgroundTransparency = 1
		label.Font = Enum.Font.GothamBlack
		label.TextSize = CONFIG.numberSize
		label.TextColor3 = Color3.fromRGB(246, 240, 230)
		label.TextStrokeTransparency = 1
		label.TextTransparency = 1
		label.Text = ""
		label.Parent = billboard

		table.insert(made.numbers, { part = host, billboard = billboard, label = label, token = 0, tween = nil, labelTween = nil })
	end
	hitPool = made
	return made
end

ensurePool()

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
	-- PASS 307: the hit pool stays; its slots go back out of sight, so the pool is made once per session
	local p = hitPool
	if p then
		if p.flash then
			if p.flash.tween then
				p.flash.tween:Cancel()
				p.flash.tween = nil
			end
			p.flash.token += 1
			p.flash.part.Transparency = 1
			p.flash.part.CFrame = PARK
		end
		for _, slot in ipairs(p.chips) do
			if slot.tween then
				slot.tween:Cancel()
				slot.tween = nil
			end
			slot.token += 1
			slot.part.Transparency = 1
			slot.part.CFrame = PARK
		end
		for _, slot in ipairs(p.numbers) do
			if slot.tween then
				slot.tween:Cancel()
				slot.tween = nil
			end
			if slot.labelTween then
				slot.labelTween:Cancel()
				slot.labelTween = nil
			end
			slot.token += 1
			slot.part.CFrame = PARK
			slot.billboard.Enabled = false
		end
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
	local slot = ensurePool().flash
	local ball = slot.part
	slot.token += 1
	local token = slot.token
	if slot.tween then
		slot.tween:Cancel()
		slot.tween = nil
	end
	ball.Size = Vector3.new(CONFIG.flashSize, CONFIG.flashSize, CONFIG.flashSize)
	ball.CFrame = CFrame.new(at)
	ball.Color = colour
	ball.Transparency = 0.15
	slot.tween = TweenService:Create(ball, TweenInfo.new(CONFIG.flashSeconds, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), {
		Transparency = 1,
		Size = Vector3.new(CONFIG.flashSize * 1.9, CONFIG.flashSize * 1.9, CONFIG.flashSize * 1.9),
	})
	slot.tween:Play()
	task.delay(CONFIG.flashSeconds + 0.05, function()
		if slot.token == token then
			ball.Transparency = 1
			ball.CFrame = PARK
		end
	end)
end

local function chips(at: Vector3, colour: Color3)
	if not Juice.on("chips") then
		return
	end
	local made = ensurePool()
	for i = 1, CONFIG.chipCount do
		made.nextChip = made.nextChip % #made.chips + 1
		local slot = made.chips[made.nextChip]
		local chip = slot.part
		slot.token += 1
		local token = slot.token
		if slot.tween then
			slot.tween:Cancel()
			slot.tween = nil
		end
		chip.Size = Vector3.new(0.16, 0.16, 0.16) * (0.7 + i * 0.1)
		chip.CFrame = CFrame.new(at + Vector3.new(math.random(-10, 10) / 20, math.random(-10, 10) / 20, math.random(-10, 10) / 20))
		chip.Color = colour
		chip.Transparency = 0
		local away = Vector3.new(math.random(-10, 10) / 10, math.random(2, 10) / 10, math.random(-10, 10) / 10)
		slot.tween = TweenService:Create(chip, TweenInfo.new(CONFIG.chipSeconds, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), {
			CFrame = chip.CFrame * CFrame.new(away * 1.6),
			Transparency = 1,
		})
		slot.tween:Play()
		task.delay(CONFIG.chipSeconds + 0.05, function()
			if slot.token == token then
				chip.Transparency = 1
				chip.CFrame = PARK
			end
		end)
	end
end

-- Pass 169: two pooled Sound instances on the character root. A hit resets and replays one; nothing
-- is made or destroyed per hit.
local hitSoundRoot = nil
local hitSounds = {}
local hitSoundIndex = 0

local function ensureHitSounds(root)
	if hitSoundRoot ~= root or #hitSounds == 0 or not hitSounds[1].Parent then
		hitSoundRoot = root
		hitSounds = {}
		for i = 1, 2 do
			local sound = Instance.new("Sound")
			sound.Name = "HG_HitTick" .. i
			sound.SoundId = CONFIG.soundId
			sound.Volume = CONFIG.soundVolume
			sound.RollOffMaxDistance = 60
			sound.Parent = root
			table.insert(hitSounds, sound)
		end
	end
	return hitSounds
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
	local sounds = ensureHitSounds(root)
	if #sounds == 0 then
		return
	end
	hitSoundIndex = hitSoundIndex % #sounds + 1
	local sound = sounds[hitSoundIndex]
	sound.SoundId = CONFIG.soundId
	sound.Volume = CONFIG.soundVolume
	sound.PlaybackSpeed = Juice.pitch()
	sound.TimePosition = 0
	sound:Play()
end

-- the seam a hit landed on, so the number can read the server's own hit count
-- PASS 295: the seam comes from `Shared/Seams`, the one finder for every model with a `SeamTier` attribute.
local Seams = require(Shared:WaitForChild("Seams"))

local function seamNear(at: Vector3)
	local best, bestDistance = nil, 8
	for _, entry in ipairs(Seams.all()) do
		if not entry.spent then
			local distance = (entry.point - at).Magnitude
			if distance < bestDistance then
				best, bestDistance = entry.model, distance
			end
		end
	end
	return best
end

local function floatNumber(at: Vector3, points: number, critical: boolean)
	if not Juice.on("numbers") then
		return
	end
	local made = ensurePool()
	made.nextNumber = made.nextNumber % #made.numbers + 1
	local slot = made.numbers[made.nextNumber]
	local host, label = slot.part, slot.label
	slot.token += 1
	local token = slot.token
	if slot.tween then
		slot.tween:Cancel()
		slot.tween = nil
	end
	if slot.labelTween then
		slot.labelTween:Cancel()
		slot.labelTween = nil
	end
	host.CFrame = CFrame.new(at)
	slot.billboard.Enabled = true
	label.TextSize = if critical then CONFIG.criticalSize else CONFIG.numberSize
	label.TextColor3 = if critical then CONFIG.criticalColour else Color3.fromRGB(246, 240, 230)
	label.TextStrokeTransparency = 0.35
	label.TextTransparency = 0
	label.Text = if critical then "CRITICAL " .. tostring(points) else tostring(points)
	slot.tween = TweenService:Create(host, TweenInfo.new(CONFIG.numberSeconds, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), {
		CFrame = host.CFrame * CFrame.new(0, CONFIG.numberRise, 0),
	})
	slot.tween:Play()
	slot.labelTween = TweenService:Create(label, TweenInfo.new(CONFIG.numberSeconds, Enum.EasingStyle.Quad, Enum.EasingDirection.In), {
		TextTransparency = 1,
		TextStrokeTransparency = 1,
	})
	slot.labelTween:Play()
	task.delay(CONFIG.numberSeconds + 0.1, function()
		if slot.token == token then
			host.CFrame = PARK
			slot.billboard.Enabled = false
		end
	end)
end

-- ---------------------------------------------------------------- the rare banner

local function bannerWidth(): number
	local camera = workspace.CurrentCamera
	local screen = camera and camera.ViewportSize.X or 1280
	return math.min(520, math.max(220, screen - 24))
end

local banner = Instance.new("TextLabel")
banner.Name = "HG_RareBanner"
banner.AnchorPoint = Vector2.new(0.5, 0)
banner.Position = UDim2.new(0.5, 0, 0, 96)
banner.Size = UDim2.fromOffset(bannerWidth(), 54)
banner.BackgroundColor3 = Color3.fromRGB(24, 20, 26)
banner.BackgroundTransparency = 0.12
banner.BorderSizePixel = 0
banner.Font = Enum.Font.GothamBlack
banner.TextSize = 18
banner.TextTruncate = Enum.TextTruncate.AtEnd
banner.TextColor3 = CONFIG.criticalColour
banner.Text = ""
banner.Visible = false
banner.Parent = gui
local bannerCorner = Instance.new("UICorner")
bannerCorner.CornerRadius = UDim.new(0, 10)
bannerCorner.Parent = banner
local bannerCamera = workspace.CurrentCamera
if bannerCamera then
	bannerCamera:GetPropertyChangedSignal("ViewportSize"):Connect(function()
		banner.Size = UDim2.fromOffset(bannerWidth(), 54)
	end)
end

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

-- Pass 169: GemCore parts carry the GemCore CollectionService tag, so the nearby-core lookup walks
-- only that short list and never the whole workspace tree.
local taggedCores = {}
local function rememberCore(inst)
	if inst and inst:IsA("BasePart") and inst.Name == "GemCore" then
		taggedCores[inst] = true
	end
end
for _, inst in ipairs(CollectionService:GetTagged("GemCore")) do
	rememberCore(inst)
end
CollectionService:GetInstanceAddedSignal("GemCore"):Connect(rememberCore)
CollectionService:GetInstanceRemovedSignal("GemCore"):Connect(function(inst)
	taggedCores[inst] = nil
end)

local function coreNear(at: Vector3)
	local best, bestDistance = nil, 6
	for inst in pairs(taggedCores) do
		if not inst.Parent then
			taggedCores[inst] = nil
		elseif inst.Name == "GemCore" and inst:IsA("BasePart") then
			local distance = (inst.Position - at).Magnitude
			if distance < bestDistance then
				best, bestDistance = inst, distance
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
	showBanner(string.format("RARE ORE - GRADE %s", tostring(name or grade)))
end

-- ---------------------------------------------------------------- the hit event

local function onImpact(at, _tier, trailColour, breaking)
	if not CONFIG.enabled then
		return
	end
	if DEBUG then
		print(string.format("[Juice] event type %s value %s", typeof(at), tostring(at)))
	end
	local colour = if typeof(trailColour) == "Color3" then trailColour else profileNow().glow
	flash(at, colour)
	local chipsOk, chipsErr = pcall(chips, at, colour)
	if not chipsOk then
		print("[Juice] chips failed: " .. tostring(chipsErr))
	end
	hitSound()
	shake(breaking == true)
	local seam = seamNear(at)
	if DEBUG then
		local handle = state.tool and state.tool:FindFirstChild("Handle")
		local blade = if handle and handle:IsA("BasePart")
			then handle.CFrame:PointToWorldSpace(Vector3.new(-handle.Size.X * 0.5, 0, 0))
			else nil
		print(string.format("[Juice] hit %s at %.2f,%.2f,%.2f | blade %.2f studs from it",
			if seam then seam.Name else "no seam", at.X, at.Y, at.Z,
			if blade then (blade - at).Magnitude else -1))
	end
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
local swingState: any = PickaxeSwing
if not swingState.HG_JuiceWrapped then
	swingState.HG_JuiceWrapped = true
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
