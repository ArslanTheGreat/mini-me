-- StarterPlayerScripts/BetaClient/MineLifeClient
-- The small health bar in the bottom left, and the swing. The server owns damage, the health
-- value and the Shards; this file only draws the bar and sends the swing.

local Players = game:GetService("Players")
local ContextActionService = game:GetService("ContextActionService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local TweenService = game:GetService("TweenService")

local player = Players.LocalPlayer
local playerGui = player:WaitForChild("PlayerGui")

local gui = Instance.new("ScreenGui")
gui.Name = "MineLifeHud"
gui.ResetOnSpawn = false
gui.Parent = playerGui

local function corner(parent, radius)
	local c = Instance.new("UICorner")
	c.CornerRadius = UDim.new(0, radius)
	c.Parent = parent
end

local bar = Instance.new("Frame")
bar.Name = "HealthBar"
bar.AnchorPoint = Vector2.new(0, 1)
bar.Position = UDim2.new(0, 16, 1, -92)
bar.Size = UDim2.fromOffset(250, 42)
bar.BackgroundColor3 = Color3.fromRGB(18, 20, 26)
bar.BackgroundTransparency = 0.12
bar.BorderSizePixel = 0
bar.Parent = gui
corner(bar, 10)

local frame = Instance.new("Frame")
frame.Name = "Track"
frame.Position = UDim2.fromOffset(40, 12)
frame.Size = UDim2.fromOffset(196, 20)
frame.BackgroundColor3 = Color3.fromRGB(46, 48, 58)
frame.BorderSizePixel = 0
frame.Parent = bar
corner(frame, 8)

local fill = Instance.new("Frame")
fill.Name = "Fill"
fill.Size = UDim2.fromScale(1, 1)
fill.BackgroundColor3 = Color3.fromRGB(140, 226, 152)
fill.BorderSizePixel = 0
fill.Parent = frame
corner(fill, 8)

local hpText = Instance.new("TextLabel")
hpText.Name = "Value"
hpText.AnchorPoint = Vector2.new(1, 0.5)
hpText.Position = UDim2.new(1, -6, 0.5, 0)
hpText.Size = UDim2.fromOffset(70, 20)
hpText.BackgroundTransparency = 1
hpText.Font = Enum.Font.GothamBold
hpText.TextSize = 18
hpText.TextXAlignment = Enum.TextXAlignment.Right
hpText.TextColor3 = Color3.fromRGB(24, 26, 32)
hpText.Text = "100"
hpText.Parent = frame

-- a drawn heart, so the bar reads without a word
local heart = Instance.new("Frame")
heart.Name = "Heart"
heart.Position = UDim2.fromOffset(10, 11)
heart.Size = UDim2.fromOffset(22, 20)
heart.BackgroundTransparency = 1
heart.Parent = bar
local lid = Instance.new("Frame")
lid.Position = UDim2.fromOffset(4, 1)
lid.Size = UDim2.fromOffset(6, 6)
lid.BackgroundColor3 = Color3.fromRGB(242, 126, 110)
lid.BorderSizePixel = 0
lid.Parent = heart
corner(lid, 100)
local rid = Instance.new("Frame")
rid.Position = UDim2.fromOffset(12, 1)
rid.Size = UDim2.fromOffset(6, 6)
rid.BackgroundColor3 = Color3.fromRGB(242, 126, 110)
rid.BorderSizePixel = 0
rid.Parent = heart
corner(rid, 100)
local body = Instance.new("Frame")
body.Position = UDim2.fromOffset(4, 4)
body.Size = UDim2.fromOffset(14, 13)
body.Rotation = 45
body.BackgroundColor3 = Color3.fromRGB(242, 126, 110)
body.BorderSizePixel = 0
body.Parent = heart
corner(body, 3)

local function healthColor(h: number): Color3
	if h > 60 then
		return Color3.fromRGB(140, 226, 152)
	elseif h > 30 then
		return Color3.fromRGB(252, 214, 118)
	end
	return Color3.fromRGB(242, 126, 110)
end

-- Pass 169: the health bar follows the Mine_Health attribute signal instead of a RenderStepped poll, and
-- only writes when the value changes.
local lastShown = 100
local function drawHealth()
	local h = player:GetAttribute("Mine_Health")
	if type(h) ~= "number" then h = 100 end
	h = math.clamp(h, 0, 100)
	if math.abs(h - lastShown) > 0.01 then
		lastShown = h
		fill:TweenSize(UDim2.fromScale(h / 100, 1), Enum.EasingDirection.Out, Enum.EasingStyle.Quad, 0.18, true)
		fill.BackgroundColor3 = healthColor(h)
		hpText.Text = tostring(math.floor(h + 0.5))
	end
end
player:GetAttributeChangedSignal("Mine_Health"):Connect(drawHealth)
drawHealth()

-- Pass 169: one persistent pickup hint instead of a new label per pickup, clamped to the screen width.
local function screenWidth(): number
	local camera = workspace.CurrentCamera
	return camera and camera.ViewportSize.X or 1280
end
local pickupHint = Instance.new("TextLabel")
pickupHint.Name = "PickupHint"
pickupHint.AnchorPoint = Vector2.new(0.5, 0.5)
pickupHint.Position = UDim2.fromScale(0.5, 0.58)
pickupHint.Size = UDim2.fromOffset(math.min(360, math.max(220, screenWidth() - 24)), 44)
pickupHint.BackgroundTransparency = 1
pickupHint.Font = Enum.Font.GothamBlack
pickupHint.TextSize = 20
pickupHint.TextColor3 = Color3.fromRGB(255, 255, 255)
pickupHint.Text = "CORE COLLECTED"
pickupHint.Visible = false
pickupHint.TextTransparency = 1
pickupHint.Parent = gui
local pickupToken = 0

local function showPickupHint(rank: Color3)
	pickupToken += 1
	local token = pickupToken
	pickupHint.TextColor3 = rank
	pickupHint.Position = UDim2.fromScale(0.5, 0.58)
	pickupHint.TextTransparency = 0
	pickupHint.Visible = true
	TweenService:Create(pickupHint, TweenInfo.new(0.9), { TextTransparency = 1, Position = UDim2.fromScale(0.5, 0.5) }):Play()
	task.delay(1, function()
		if pickupToken == token then
			pickupHint.Visible = false
		end
	end)
end

local hintCamera = workspace.CurrentCamera
if hintCamera then
	hintCamera:GetPropertyChangedSignal("ViewportSize"):Connect(function()
		pickupHint.Size = UDim2.fromOffset(math.min(360, math.max(220, screenWidth() - 24)), 44)
	end)
end

-- Pass 90: no button on the game view. A tap anywhere in the world swings, a mouse click swings, and F
-- swings on a keyboard. The handlers at the foot of this file already cover every one of those.
-- The swing. The hit and the damage are on the server.
local PickaxeSwing = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("PickaxeSwing"))
local PickaxeClip = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("PickaxeClip"))

local remotes = ReplicatedStorage:WaitForChild("MineLifeRemotes", 30)

-- tool feel: the trail takes the pickaxe tier colour.
local TOOL_TRAIL = {
	Color3.fromRGB(228, 178, 106),
	Color3.fromRGB(138, 206, 120),
	Color3.fromRGB(78, 224, 230),
	Color3.fromRGB(176, 132, 242),
	Color3.fromRGB(255, 255, 255),
}
-- The combo's timing lives in PickaxeClip: 20 frames per strike at 30 fps, then holds of 28, 30 and 32
-- frames. The tier only changes the trail colour and the reach.
local function pickTier(): number
	local p = player:GetAttribute("BETA_Pick")
	if type(p) ~= "number" then
		return 1
	end
	return math.clamp(math.floor(p), 1, 5)
end

-- PASS 307: THE SWING TRAIL IS ONE POOL. `swingArm` used to make a Neon part on every swing and destroy
-- it 0.55 s later: one part per swing on the phone. Two slots cover the fastest local swing (0.4 s apart)
-- with a trail that lives 0.55 s. The pool is made once at join, parked below the map, and a swing only
-- reuses a slot.
local TRAIL_SLOTS = 2
local TRAIL_PARK = CFrame.new(0, -500, 0)
local trailFolder = nil
local trailSlots = {}
local nextTrail = 0

local function ensureTrailPool()
	if trailFolder and trailFolder.Parent then
		return
	end
	local stale = workspace:FindFirstChild("HG_TrailPool")
	if stale then
		stale:Destroy()
	end
	local folder = Instance.new("Folder")
	folder.Name = "HG_TrailPool"
	folder.Parent = workspace
	trailFolder = folder
	trailSlots = {}
	for _ = 1, TRAIL_SLOTS do
		local piece = Instance.new("Part")
		piece.Name = "SwingTrail"
		piece.Size = Vector3.new(0.2, 1.2, 6)
		piece.CFrame = TRAIL_PARK
		piece.Material = Enum.Material.Neon
		piece.Transparency = 1
		piece.Anchored = true
		piece.CanCollide = false
		piece.CanQuery = false
		piece.Parent = folder
		table.insert(trailSlots, { part = piece, token = 0, tween = nil })
	end
end

ensureTrailPool()

-- a real third person swing: the keyframed track in Shared/PickaxeSwing writes the Motor6D animation
-- channel (wind-up, arc down, follow-through, snap back, recover), so the whole arm is not tweened
local function swingArm(breaking: boolean, trail: Color3, onImpact, hasPickaxe: boolean?)
	local ch = player.Character
	local kind = if breaking then "breaking" else "swing"
	PickaxeSwing.play(ch, kind, onImpact)
	-- bare hands swing the arm but draw no pickaxe trail or tier juice
	if hasPickaxe == false then
		return
	end
	local root = ch and ch:FindFirstChild("HumanoidRootPart")
	if root then
		ensureTrailPool()
		nextTrail = nextTrail % #trailSlots + 1
		local slot = trailSlots[nextTrail]
		local trailPart = slot.part
		slot.token += 1
		local token = slot.token
		if slot.tween then
			slot.tween:Cancel()
			slot.tween = nil
		end
		trailPart.Size = Vector3.new(0.2, 1.2, 6)
		trailPart.CFrame = (root :: BasePart).CFrame * CFrame.new(0.8, 0.5, -3.4)
		trailPart.Color = if breaking then Color3.fromRGB(255, 255, 255) else trail
		trailPart.Transparency = 0.18
		slot.tween = TweenService:Create(trailPart, TweenInfo.new(0.42), { Transparency = 1, Size = Vector3.new(0.1, 2.2, 7.4) })
		slot.tween:Play()
		task.delay(0.55, function()
			if slot.token == token then
				if slot.tween then
					slot.tween:Cancel()
					slot.tween = nil
				end
				trailPart.Transparency = 1
				trailPart.CFrame = TRAIL_PARK
			end
		end)
	end
end

-- Pass 91 replayed the arm when the server landed a blow. Pass 136 lands the blow from the arm's own
-- impact marker, so that replay started a second swing 0.3 s behind the first one: it is gone.

-- Pass 109: the pickaxe is a real Tool now, so the reach and the tier come off the tool itself.
local function toolOnCharacter(): Instance?
	local ch = player.Character
	if not ch then
		return nil
	end
	for _, child in ipairs(ch:GetChildren()) do
		if child:IsA("Tool") and child:GetAttribute("ToolId") == "pickaxe" then
			return child
		end
	end
	return nil
end

local function reachNow(): number
	local tool = toolOnCharacter()
	local r = tool and tool:GetAttribute("Reach")
	if type(r) == "number" and r > 0 then
		return r
	end
	return 10
end

-- Pass 161: one line per swing names the seam the blow is aimed at, so a swing that lands nothing is never
-- silent. The server still picks the seam; this only says what the client saw when it sent the blow.
-- PASS 295: the seam list comes from `Shared/Seams`, which finds every model with a `SeamTier` attribute
-- wherever it lives. The old walk of `BETA_Nodes` and `HG_Ore_*` is gone: the mine keeps its outcrops under
-- `VillageCavern/Tier_*`, so that walk found nothing.
local Seams = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Seams"))

local function seamAhead(aim: Vector3): (string, string)
	local ch = player.Character
	local root = ch and ch:FindFirstChild("HumanoidRootPart")
	if not root then
		return "none", "no root"
	end
	local best, bestD, bestFacing = nil, math.huge, -1
	for _, entry in ipairs(Seams.all()) do
		if not entry.spent then
			local delta = entry.point - root.Position
			local d = delta.Magnitude
			local facing = if d > 0.1 then delta.Unit:Dot(aim) else 1
			if d < bestD then
				best, bestD, bestFacing = entry.model, d, facing
			end
		end
	end
	if not best then
		return "none", "no model in this place carries a SeamTier attribute"
	end
	return best.Name, string.format("%.1f studs, facing %.2f", bestD, bestFacing)
end

-- PASS 301: the three-strike combo. One tap starts strike 1; a tap during the 20-frame stroke is ignored
-- (too fast, no queue and no skip); a tap during the hold buffers exactly one next strike, which starts when
-- the hold ends; no tap during the hold rests the chain, so the next tap starts strike 1 again (too slow).
-- The buffered sequence loops 1 -> 2 -> 3 -> 1. Damage and dig still land only from the contact callback.
local combo = PickaxeClip.newCombo()

local function publishCombo(stage: number, phase: string, buffered: boolean)
	local row = if stage > 0 then PickaxeClip.strike(stage) else nil
	local targets = { player }
	local ch = player.Character
	if ch then
		table.insert(targets, ch)
	end
	for _, target in ipairs(targets) do
		target:SetAttribute("HG_ComboStage", stage)
		target:SetAttribute("HG_ComboPhase", phase)
		target:SetAttribute("HG_ComboBuffered", buffered)
		target:SetAttribute("HG_ContactFrames", PickaxeClip.contactFramesText())
		target:SetAttribute("HG_ComboTotalFrames", PickaxeClip.COMBO_TOTAL_FRAMES)
		target:SetAttribute("HG_ComboTotalSeconds", PickaxeClip.COMBO_TOTAL_SECONDS)
		if row then
			target:SetAttribute("HG_ComboName", row.name)
			target:SetAttribute("HG_ContactFrame", row.contactFrame)
			target:SetAttribute("HG_ContactTime", row.contactTime)
			target:SetAttribute("HG_ComboHold", row.holdFrames)
			target:SetAttribute("HG_ComboStageFrames", row.totalFrames)
			target:SetAttribute("HG_ComboFollowFrame", row.followFrame)
			target:SetAttribute("HG_ComboLoop", combo.loops or 0)
		end
	end
end

print("[Swing] combo: " .. PickaxeClip.describeCombo())
publishCombo(0, "idle", false)

local function liveSwingRemote()
	-- PASS 314: find the Swing remote again at contact, so a rebuilt folder cannot leave a dead reference.
	local folder = ReplicatedStorage:FindFirstChild("MineLifeRemotes")
	local fresh = folder and folder:FindFirstChild("Swing")
	if fresh and fresh:IsA("RemoteEvent") then
		return fresh
	end
	local saved = remotes and remotes:FindFirstChild("Swing")
	return if saved and saved:IsA("RemoteEvent") then saved else nil
end

-- Pass 171: the combo clock is connected only while a strike is running. comboStep already answers idle
-- when stage is 0, so a permanent Heartbeat only burned a call per frame between swings.
local comboConn = nil
local startStrikeRef

local function stopComboLoop()
	if comboConn then
		comboConn:Disconnect()
		comboConn = nil
	end
end

local function comboBeat(dt)
	local action, stage, fromStage = PickaxeClip.comboStep(combo, dt)
	if action == "advance" then
		print(string.format("[Swing] stage %d hold ended: starting stage %d", fromStage, stage))
		startStrikeRef(stage)
	elseif action == "end" then
		publishCombo(0, "idle", false)
		print(string.format("[Swing] stage %d hold ended with no tap: combo rests, next tap starts stage 1", fromStage))
	end
	if combo.stage == 0 then
		stopComboLoop()
	end
end

local function startComboLoop()
	if not comboConn then
		comboConn = RunService.Heartbeat:Connect(comboBeat)
	end
end

local function startStrike(stage: number)
	local ch = player.Character
	local hum = ch and ch:FindFirstChildOfClass("Humanoid")
	if not hum or hum.Health <= 0 then
		PickaxeClip.comboReset(combo)
		stopComboLoop()
		publishCombo(0, "idle", false)
		return
	end
	startComboLoop()
	local row = PickaxeClip.strike(stage)
	local hasPickaxe = toolOnCharacter() ~= nil
	local tier = pickTier()
	local trail = TOOL_TRAIL[tier]
	local camera = workspace.CurrentCamera
	local aim = if camera then camera.CFrame.LookVector else Vector3.new(0, 0, -1)
	publishCombo(stage, "active", false)
	print(string.format("[Swing] stage %d/3 %s: %d frames at %d fps + %d hold = %d frames (%.4f s), contact frame %d at %.4f s",
		stage, row.name, row.frames, PickaxeClip.FPS, row.holdFrames, row.totalFrames,
		row.totalFrames / PickaxeClip.FPS, row.contactFrame, row.contactTime))
	-- the arc vector the server tests the seam against, on the record in the log
	print(string.format("[Swing] arc aim %.2f,%.2f,%.2f tier %d reach %.1f", aim.X, aim.Y, aim.Z, tier, reachNow()))
	local sent = false
	-- Pass 136: the arm starts on the tap, but the blow waits for the contact frame recorded in the strike row.
	swingArm(false, trail, function()
		if sent then
			return
		end
		sent = true
		local target, where = seamAhead(aim)
		print(string.format("[Swing] sent at stage %d contact frame %d (%.4f s): aim %.2f,%.2f,%.2f, target %s (%s)",
			stage, row.contactFrame, row.contactTime, aim.X, aim.Y, aim.Z, target, where))
		local ev = liveSwingRemote()
		if ev then
			ev:FireServer(aim)
		else
			print("[Swing] no Swing remote: MineLifeRemotes is missing, so this blow cannot land")
		end
			end, hasPickaxe)
end
startStrikeRef = startStrike

local function swing()
	local ch = player.Character
	local hum = ch and ch:FindFirstChildOfClass("Humanoid")
	if not hum or hum.Health <= 0 then
		return
	end
	local action, stage = PickaxeClip.comboTap(combo)
	if action == "start" then
		startStrike(stage)
	elseif action == "slow" then
		print("[Swing] hold ended with no tap: too slow, so this tap starts stage 1 again")
		startStrike(stage)
	elseif action == "buffer" then
		publishCombo(stage, "hold", true)
		print(string.format("[Swing] tap during stage %d hold: stage %d buffered for the hold end",
			stage, PickaxeClip.nextStage(stage)))
	else
		print(string.format("[Swing] tap during stage %d stroke: too fast, ignored; no queue and no skipped stage", stage))
	end
end

-- Pass 171: CorePop flashes are two pooled Neon balls in one folder; a drop moves a free slot instead of
-- creating and destroying a Part, and a token keeps an older hide from closing a newer flash.
local CORE_SLOTS = 2
local CORE_PARK = CFrame.new(0, -500, 0)
local corePool = nil
local nextCore = 0

local function ensureCorePool()
	local folder = workspace:FindFirstChild("HG_CorePool")
	if corePool and folder == corePool.folder then
		return corePool
	end
	if not folder then
		folder = Instance.new("Folder")
		folder.Name = "HG_CorePool"
		folder.Parent = workspace
	end
	local made = { folder = folder, slots = {} }
	for _ = 1, CORE_SLOTS do
		local flash = Instance.new("Part")
		flash.Name = "HG_CoreFlash"
		flash.Shape = Enum.PartType.Ball
		flash.Size = Vector3.new(2, 2, 2)
		flash.CFrame = CORE_PARK
		flash.Material = Enum.Material.Neon
		flash.Transparency = 1
		flash.Anchored = true
		flash.CanCollide = false
		flash.CanQuery = false
		flash.CanTouch = false
		flash.CastShadow = false
		flash.Parent = folder
		table.insert(made.slots, { part = flash, token = 0, tween = nil })
	end
	corePool = made
	return made
end

local function popFlash(at, rank)
	local made = ensureCorePool()
	nextCore = nextCore % #made.slots + 1
	local slot = made.slots[nextCore]
	local flash = slot.part
	slot.token += 1
	local token = slot.token
	if slot.tween then
		slot.tween:Cancel()
		slot.tween = nil
	end
	flash.Size = Vector3.new(2, 2, 2)
	flash.CFrame = CFrame.new(at)
	flash.Color = rank
	flash.Transparency = 0.2
	slot.tween = TweenService:Create(flash, TweenInfo.new(0.5), { Transparency = 1, Size = Vector3.new(7, 7, 7) })
	slot.tween:Play()
	task.delay(0.6, function()
		if slot.token == token then
			flash.Transparency = 1
			flash.CFrame = CORE_PARK
		end
	end)
end

ensureCorePool()

if remotes then
	local impact = remotes:WaitForChild("Impact", 20)
	if impact then
		impact.OnClientEvent:Connect(function(_at, _tier, trail, breaking)
			if breaking then
				-- 60 ms of hit-stop on the breaking blow, no camera movement
			swingArm(true, Color3.fromRGB(255, 255, 255))
				-- pass 153: the shard count pops once, on the break only, and nothing else on screen moves
				local pop = _G.HG_WalletPop
				if type(pop) == "function" then
					pcall(pop, "Shards")
				end
			end
		end)
	end
	local pop = remotes:WaitForChild("CorePop", 20)
	if pop then
		pop.OnClientEvent:Connect(popFlash)
	end
	local pickup = remotes:WaitForChild("Pickup", 20)
	if pickup then
		pickup.OnClientEvent:Connect(function(rank, tier)
			print("[Mining] picked up the " .. tostring(tier) .. " core")
			showPickupHint(rank)
		end)
	end
end

-- Pass 135: this block used to lerp Lighting.Brightness and Lighting.Ambient for the player below y -20, which
-- is a per-player light and one of the three client writers the survey found. The mine's mood is the server's
-- now: ZoneLight holds the fixed dark preset while a player is inside the workings, and every player sees it.

-- Pass 109: one input path. A tap anywhere, a mouse click, F and the gamepad X all land in the same
-- handler. The old path listened on UserInputService and returned when `processed` was true, so any tap
-- the camera or the HUD had already eaten never reached the swing. That is why it felt dead.
local function onSwingAction(_name: string, state: Enum.UserInputState)
	if state == Enum.UserInputState.Begin then
		swing()
	end
	-- Pass, not Sink: the camera keeps its drag, and the swing happens as well
	return Enum.ContextActionResult.Pass
end

ContextActionService:BindAction("HG_Swing", onSwingAction, false,
	Enum.UserInputType.MouseButton1, Enum.UserInputType.Touch, Enum.KeyCode.F, Enum.KeyCode.ButtonX)

-- Pass 110: one entry for a press, so the pad, a tap and the test hook all run the same code and the rig
-- can read the camera state at the moment of the swing. The hook is inert unless the place attribute
-- HG_TestHook is true, so it does nothing in normal play.
local swingResult = Instance.new("BindableEvent")
swingResult.Name = "HG_SwingTestResult"
swingResult.Parent = ReplicatedStorage

local function cameraReport()
	local cam = workspace.CurrentCamera
	local ch = player.Character
	local root = ch and ch:FindFirstChild("HumanoidRootPart")
	local subject = cam and cam.CameraSubject
	return {
		cameraType = if cam then tostring(cam.CameraType) else "none",
		subject = if subject then subject.ClassName else "none",
		distance = if cam and root then (cam.CFrame.Position - (root :: BasePart).Position).Magnitude else -1,
	}
end

local function pressSwing(source: string)
	swing()
	swingResult:Fire(cameraReport(), source)
end

-- Pass 136: the camera shake is the one piece of screen movement a player may want, so it is off by
-- default and `/shake` turns it on for this player only. The hit does not depend on it.
player.Chatted:Connect(function(message: string)
	if string.lower(message) ~= "/shake" then
		return
	end
	local on = player:GetAttribute("HG_CamShake") == true
	player:SetAttribute("HG_CamShake", not on)
	print(string.format("[Swing] camera shake %s", if on then "off" else "on"))
end)

-- Pass 110: no on-screen swing button. The owner's rule, given twice: no SWING button, no SPRINT button,
-- no BOARD button. A tap anywhere in the world swings, through the HG_Swing binding above, and the Tool's
-- own Activated is the second desktop trigger. Nothing is drawn for the swing.
print("[Swing] input ready: HG_Swing bound to mouse, touch, F and ButtonX, no on-screen button")

-- the rig's tap: same function a real tap runs, gated by the place attribute
local swingTest = Instance.new("BindableEvent")
swingTest.Name = "HG_SwingTest"
swingTest.Parent = ReplicatedStorage
swingTest.Event:Connect(function()
	local open = workspace:GetAttribute("HG_TestHook") or game:GetAttribute("HG_TestHook")
	if not open then
		print("[Swing] test hook called while HG_TestHook is false, ignored")
		return
	end
	pressSwing("hook")
end)

-- Pass 109: a real Tool is the second desktop trigger. Hooked once per tool, never once per click, and the
-- tool's own `toolanim` mark plays the built-in Slash swing, so no animation upload is needed.
local hooked: { [Instance]: boolean } = setmetatable({}, { __mode = "k" }) :: any

local function hookTool(tool: Instance)
	if not tool:IsA("Tool") or hooked[tool] then
		return
	end
	hooked[tool] = true
	local asTool = tool :: Tool
	asTool.Activated:Connect(function()
		swing()
	end)
	asTool.Equipped:Connect(function()
		local mark = tool:FindFirstChild("toolanim")
		print(string.format("[Swing] %s equipped, swing mark %s", tool.Name,
			if mark and mark:IsA("StringValue") then mark.Value else "none, the Animator clip swings the arm"))
	end)
	asTool.Unequipped:Connect(function()
		-- keep the hook: the connection still exists after a re-equip, so clearing it here would connect
		-- Activated twice and fire two swings on one click
		print(string.format("[Swing] %s put away", tool.Name))
	end)
	print(string.format("[Swing] tool hooked: %s, Handle %s, RequiresHandle %s", tool.Name,
		tostring(tool:FindFirstChild("Handle") ~= nil), tostring(asTool.RequiresHandle)))
end

local bpConn = nil

local function watchTools()
	local ch = player.Character
	if not ch then
		return
	end
	for _, c in ipairs(ch:GetChildren()) do
		if c:IsA("Tool") then
			hookTool(c)
		end
	end
	ch.ChildAdded:Connect(function(c)
		if c:IsA("Tool") then
			task.defer(hookTool, c)
		end
	end)
	local bp = player:FindFirstChildOfClass("Backpack")
	if bp then
		for _, c in ipairs(bp:GetChildren()) do
			if c:IsA("Tool") then
				hookTool(c)
			end
		end
		-- Pass 171: Backpack outlives the character, so replace its old connection instead of adding one per respawn.
		if bpConn then
			bpConn:Disconnect()
		end
		bpConn = bp.ChildAdded:Connect(function(c)
			if c:IsA("Tool") then
				task.defer(hookTool, c)
			end
		end)
	end
end

watchTools()
player.CharacterAdded:Connect(function()
	PickaxeClip.comboReset(combo)
	stopComboLoop()
	publishCombo(0, "idle", false)
	task.wait(0.6)
	watchTools()
end)

return "MineLifeClient ready"
