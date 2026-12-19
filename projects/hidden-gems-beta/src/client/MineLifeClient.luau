-- StarterPlayerScripts/BetaClient/MineLifeClient
-- The small health bar in the bottom left, and the swing. The server owns damage, the health
-- value and the Shards; this file only draws the bar and sends the swing.

local Players = game:GetService("Players")
local ContextActionService = game:GetService("ContextActionService")
local UserInput = game:GetService("UserInputService")
local GuiService = game:GetService("GuiService")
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
-- Round 16: on a narrow phone the health bar lifts 11 px so the two-row bottom bar fits under it.
-- Round 19: on a desktop viewport the bar lifts clear of QuestPanel, right of GuideButton.
local function liftHealthBar()
	local width = gui.AbsoluteSize.X
	local phone = width > 0 and width < 390
	local yOffset = if phone then -103 else -92
	bar.Position = UDim2.new(0, 16, 1, yOffset)
	if phone then
		return
	end
	local guide = playerGui:FindFirstChild("GuideHud")
	local quest = guide and guide:FindFirstChild("QuestPanel")
	if not (quest and quest:IsA("GuiObject")) then
		return
	end
	local guiPos = gui.AbsolutePosition
	local guiSize = gui.AbsoluteSize
	local barW = bar.Size.X.Offset
	local barH = bar.Size.Y.Offset
	local barX = guiPos.X + 16
	local barY = guiPos.Y + guiSize.Y + yOffset - barH
	local qPos = quest.AbsolutePosition
	local qSize = quest.AbsoluteSize
	if not (barX < qPos.X + qSize.X and qPos.X < barX + barW and barY < qPos.Y + qSize.Y and qPos.Y < barY + barH) then
		return
	end
	local button = guide and guide:FindFirstChild("GuideButton")
	local buttonRight = if button and button:IsA("GuiObject") then button.AbsolutePosition.X + button.AbsoluteSize.X else qPos.X + 150
	local gapX = 8
	local gapY = 12
	local x = math.max(16, buttonRight + gapX)
	local top = qPos.Y - gapY - barH
	bar.Position = UDim2.new(0, math.floor(x - guiPos.X), 1, math.floor(top - guiPos.Y - guiSize.Y + barH))
end
liftHealthBar()
gui:GetPropertyChangedSignal("AbsoluteSize"):Connect(liftHealthBar)
task.spawn(function()
	local guide = playerGui:WaitForChild("GuideHud", 15)
	if not guide then
		return
	end
	local quest = guide:WaitForChild("QuestPanel", 15)
	if not quest then
		return
	end
	for _, item in ipairs({ guide, quest }) do
		if item:IsA("GuiObject") then
			item:GetPropertyChangedSignal("AbsolutePosition"):Connect(liftHealthBar)
			item:GetPropertyChangedSignal("AbsoluteSize"):Connect(liftHealthBar)
		end
	end
	liftHealthBar()
end)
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

-- 2026-12-19: player level and EXP progress bar, under the health bar.
local expBar = Instance.new("Frame")
expBar.Name = "LevelBar"
expBar.AnchorPoint = Vector2.new(0, 1)
expBar.Size = UDim2.fromOffset(250, 20)
expBar.BackgroundColor3 = Color3.fromRGB(18, 20, 26)
expBar.BackgroundTransparency = 0.18
expBar.BorderSizePixel = 0
expBar.Parent = gui
corner(expBar, 8)
local expTrack = Instance.new("Frame")
expTrack.Name = "Track"
expTrack.Position = UDim2.fromOffset(48, 5)
expTrack.Size = UDim2.fromOffset(196, 10)
expTrack.BackgroundColor3 = Color3.fromRGB(46, 48, 58)
expTrack.BorderSizePixel = 0
expTrack.Parent = expBar
corner(expTrack, 5)
local expFill = Instance.new("Frame")
expFill.Name = "Fill"
expFill.Size = UDim2.fromScale(0, 1)
expFill.BackgroundColor3 = Color3.fromRGB(190, 156, 245)
expFill.BorderSizePixel = 0
expFill.Parent = expTrack
corner(expFill, 5)
local lvText = Instance.new("TextLabel")
lvText.Name = "Level"
lvText.Position = UDim2.fromOffset(6, 0)
lvText.Size = UDim2.fromOffset(42, 20)
lvText.BackgroundTransparency = 1
lvText.Font = Enum.Font.GothamBold
lvText.TextSize = 12
lvText.TextColor3 = Color3.fromRGB(220, 205, 255)
lvText.TextXAlignment = Enum.TextXAlignment.Left
lvText.Text = "LV 1"
lvText.Parent = expBar
local expText = Instance.new("TextLabel")
expText.Name = "Value"
expText.AnchorPoint = Vector2.new(1, 0.5)
expText.Position = UDim2.new(1, -6, 0.5, 0)
expText.Size = UDim2.fromOffset(90, 14)
expText.BackgroundTransparency = 1
expText.Font = Enum.Font.Gotham
expText.TextSize = 10
expText.TextXAlignment = Enum.TextXAlignment.Right
expText.TextColor3 = Color3.fromRGB(236, 232, 248)
expText.Text = "0 / 30"
expText.Parent = expBar
local function placeExpBar()
	expBar.Position = UDim2.new(bar.Position.X.Scale, bar.Position.X.Offset, bar.Position.Y.Scale, bar.Position.Y.Offset + 24)
end
placeExpBar()
bar:GetPropertyChangedSignal("Position"):Connect(placeExpBar)
local function drawLevel()
	local lv = tonumber(player:GetAttribute("W_Level")) or 1
	local now = tonumber(player:GetAttribute("W_ExpNow")) or 0
	local need = tonumber(player:GetAttribute("W_ExpNeed")) or 0
	if lv ~= lv or now ~= now or need ~= need then
		return
	end
	lvText.Text = "LV " .. tostring(math.floor(lv))
	if need > 0 then
		expFill.Size = UDim2.fromScale(math.clamp(now / need, 0, 1), 1)
		expText.Text = string.format("%d / %d", math.floor(now), math.floor(need))
	else
		expFill.Size = UDim2.fromScale(1, 1)
		expText.Text = "MAX"
	end
end
for _, key in ipairs({ "W_Level", "W_ExpNow", "W_ExpNeed" }) do
	player:GetAttributeChangedSignal(key):Connect(drawLevel)
end
drawLevel()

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
	-- Pass 46 round 01: a non-number or NaN health must read as the low colour, not error the compare.
	if type(h) ~= "number" or h ~= h then
		h = 0
	end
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
	-- Pass 21 round 14: a NaN Mine_Health must read as full, not stall the bar on a stale value.
	if type(h) ~= "number" or h ~= h then h = 100 end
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
local function finiteNumber(value, fallback: number): number
	if type(value) == "number" and value == value and value ~= math.huge and value ~= -math.huge then
		return value
	end
	return fallback
end

local function screenWidth(): number
	local camera = workspace.CurrentCamera
	-- Pass 40 round 2: a non-Instance CurrentCamera must not be read for its viewport size.
	if camera ~= nil and typeof(camera) ~= "Instance" then
		camera = nil
	end
	local width = camera and camera.ViewportSize.X or 0
	width = finiteNumber(width, 0)
	if width <= 0 then
		return 320
	end
	return width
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
local pickupTween: Tween? = nil

local function showPickupHint(rank: Color3)
	pickupToken += 1
	local token = pickupToken
	if pickupTween then
		pickupTween:Cancel()
		pickupTween = nil
	end
	pickupHint.TextColor3 = rank
	pickupHint.Position = UDim2.fromScale(0.5, 0.58)
	pickupHint.TextTransparency = 0
	pickupHint.Visible = true
	pickupTween = TweenService:Create(pickupHint, TweenInfo.new(0.9), { TextTransparency = 1, Position = UDim2.fromScale(0.5, 0.5) })
	pickupTween:Play()
	task.delay(1, function()
		if pickupToken == token then
			pickupHint.Visible = false
		end
	end)
end

local function clearPickupHint()
	pickupToken += 1
	if pickupTween then
		pickupTween:Cancel()
		pickupTween = nil
	end
	pickupHint.Visible = false
	pickupHint.TextTransparency = 1
	pickupHint.Position = UDim2.fromScale(0.5, 0.58)
end

local hintCamera = nil
local hintCameraConn = nil

local function bindHintCamera()
	local camera = workspace.CurrentCamera
	-- Pass 40 round 1: a non-Instance CurrentCamera must not be read for its viewport signal.
	if camera ~= nil and typeof(camera) ~= "Instance" then
		camera = nil
	end
	if camera == hintCamera then
		return
	end
	if hintCameraConn then
		hintCameraConn:Disconnect()
		hintCameraConn = nil
	end
	hintCamera = camera
	if camera then
		hintCameraConn = camera:GetPropertyChangedSignal("ViewportSize"):Connect(function()
			pickupHint.Size = UDim2.fromOffset(math.min(360, math.max(220, screenWidth() - 24)), 44)
		end)
	end
	pickupHint.Size = UDim2.fromOffset(math.min(360, math.max(220, screenWidth() - 24)), 44)
end

bindHintCamera()
workspace:GetPropertyChangedSignal("CurrentCamera"):Connect(bindHintCamera)

-- Pass 90: no button on the game view. A tap anywhere in the world swings, a mouse click swings, and F
-- swings on a keyboard. The handlers at the foot of this file already cover every one of those.
-- The swing. The hit and the damage are on the server.
local PickaxeSwing = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("PickaxeSwing"))
local PickaxeClip = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("PickaxeClip"))
local PickaxeTiers = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("PickaxeTiers"))

local remotes = ReplicatedStorage:WaitForChild("MineLifeRemotes", 30)

-- The pattern's timing lives in PickaxeClip: every click plays one 20-frame swing at 30 fps with contact
-- on frame 7. The clicks repeat straight down, left diagonal, right diagonal, then straight down again.
local function pickTier(): number
	-- Pass 4 round 20: the equipped pickaxe Tier is the authority; BETA_Pick is only the fallback.
	local ch = player.Character
	-- Pass 40 round 4: a non-Instance player.Character must not be walked for tools.
	if ch ~= nil and typeof(ch) ~= "Instance" then
		ch = nil
	end
	if ch then
		for _, child in ipairs(ch:GetChildren()) do
			if child:IsA("Tool") and child:GetAttribute("ToolId") == "pickaxe" then
				local key = child:GetAttribute("Tier")
				if type(key) == "string" and type(PickaxeTiers.byKey) == "function" then
					local record = PickaxeTiers.byKey(key)
					-- Pass 27 round 11: a non-finite record pick must not poison the tier clamp.
					if record and type(record.pick) == "number" and record.pick == record.pick and math.abs(record.pick) ~= math.huge then
						return math.clamp(math.floor(record.pick), 1, PickaxeTiers.MAX_TIER)
					end
				end
				break
			end
		end
	end
	local p = player:GetAttribute("BETA_Pick")
	if type(p) ~= "number" then
		return 1
	end
	-- Pass 21 round 15: an infinite or NaN BETA_Pick must read as tier 1.
	if p ~= p or math.abs(p) == math.huge then
		return 1
	end
	return math.clamp(math.floor(p), 1, PickaxeTiers.MAX_TIER)
end

-- A real R6 swing: Shared/PickaxeSwing writes the R6 Right Shoulder on the 30 fps clip clock.
local function swingArm(onImpact)
	local ch = player.Character
	PickaxeSwing.play(ch, "swing", onImpact)
end

-- Pass 91 replayed the arm when the server landed a blow. Pass 136 lands the blow from the arm's own
-- impact marker, so that replay started a second swing 0.3 s behind the first one: it is gone.

-- Pass 109: the pickaxe is a real Tool now, so the reach and the tier come off the tool itself.
local function toolOnCharacter(): Instance?
	local ch = player.Character
	-- Pass 40 round 5: a non-Instance player.Character must not be walked for tools.
	if ch ~= nil and typeof(ch) ~= "Instance" then
		ch = nil
	end
	if not ch then
		return nil
	end
	for _, child in ipairs(ch:GetChildren()) do
		if child:IsA("Tool") and child:GetAttribute("ToolId") == "pickaxe" then
			-- Pass 6 round 5: a pickaxe without a Handle BasePart cannot swing; bare hand does nothing.
			local handle = child:FindFirstChild("Handle")
			if handle and handle:IsA("BasePart") then
				return child
			end
		end
	end
	return nil
end

local function reachNow(): number
	local tool = toolOnCharacter()
	local r = tool and tool:GetAttribute("Reach")
	-- Pass 23 round 19: a NaN or infinite Reach must fall back to 13.
	if type(r) == "number" and r == r and r > 0 and math.abs(r) ~= math.huge then
		return r
	end
	return 13
end

-- Pass 161: one line per swing names the seam the blow is aimed at, so a swing that lands nothing is never
-- silent. The server still picks the seam; this only says what the client saw when it sent the blow.
-- PASS 295: the seam list comes from `Shared/Seams`, which finds every model with a `SeamTier` attribute
-- wherever it lives. The old walk of `BETA_Nodes` and `HG_Ore_*` is gone: the mine keeps its outcrops under
-- `VillageCavern/Tier_*`, so that walk found nothing.
local Seams = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Seams"))

local function seamAhead(aim: Vector3): (string, string)
	local ch = player.Character
	-- Pass 40 round 6: a non-Instance player.Character must not be read for its root.
	if ch ~= nil and typeof(ch) ~= "Instance" then
		ch = nil
	end
	local root = ch and ch:FindFirstChild("HumanoidRootPart")
	if not root then
		return "none", "no root"
	end
	-- Pass 24 round 7: a non-BasePart or non-finite root must not feed the seam distance scan.
	if not root:IsA("BasePart") then
		return "none", "no root"
	end
	local rootPos = (root :: BasePart).Position
	if rootPos.X ~= rootPos.X or rootPos.Y ~= rootPos.Y or rootPos.Z ~= rootPos.Z
		or math.abs(rootPos.X) == math.huge or math.abs(rootPos.Y) == math.huge or math.abs(rootPos.Z) == math.huge then
		return "none", "root position is not finite"
	end
	local best, bestD, bestFacing = nil, math.huge, -1
	for _, entry in ipairs(Seams.all()) do
		if not entry.spent then
			local delta = entry.point - rootPos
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

-- Every stroke runs through the same three-stage pattern and contact callback.
-- A held pointer can request another stroke after recovery and server confirmation.
local pattern = PickaxeClip.newPattern()
local nextSwingAt = 0

local function publishPattern(stage: number, phase: string, buffered: boolean)
	-- Pass 46 round 02: a non-number, NaN or infinite stage must read as idle 0, not error the compare.
	if type(stage) ~= "number" or stage ~= stage or math.abs(stage) == math.huge then
		stage = 0
	end
	local row = if stage > 0 then PickaxeClip.strike(stage) else nil
	local targets = { player }
	local ch = player.Character
	-- Pass 42 round 3: a non-Instance character must not be given attributes.
	if ch ~= nil and typeof(ch) ~= "Instance" then
		ch = nil
	end
	if ch then
		table.insert(targets, ch)
	end
	for _, target in ipairs(targets) do
		target:SetAttribute("HG_ComboStage", stage)
		target:SetAttribute("HG_ComboPhase", phase)
		target:SetAttribute("HG_ComboBuffered", buffered)
		target:SetAttribute("HG_ContactFrames", PickaxeClip.contactFramesText())
		target:SetAttribute("HG_ComboTotalFrames", PickaxeClip.PATTERN_TOTAL_FRAMES)
		target:SetAttribute("HG_ComboTotalSeconds", PickaxeClip.PATTERN_TOTAL_SECONDS)
		target:SetAttribute("HG_PatternNextStage", pattern.nextStage or 1)
		target:SetAttribute("HG_PatternResetSeconds", PickaxeClip.PATTERN_RESET_SECONDS)
		target:SetAttribute("HG_PatternCount", PickaxeClip.PATTERN_COUNT)
		target:SetAttribute("HG_PatternResets", pattern.resets or 0)
		if row then
			target:SetAttribute("HG_ComboName", row.name)
			target:SetAttribute("HG_SwingId", row.id)
			target:SetAttribute("HG_ContactFrame", row.contactFrame)
			target:SetAttribute("HG_ContactTime", row.contactTime)
			target:SetAttribute("HG_ComboHold", row.holdFrames)
			target:SetAttribute("HG_ComboStageFrames", row.totalFrames)
			target:SetAttribute("HG_ComboFollowFrame", row.followFrame)
			target:SetAttribute("HG_ComboLoop", pattern.loops or 0)
		else
			-- Pass 11 round 14: idle or reset clears the last swing's name, id and contact timing, so a
			-- reader never sees a stale HG_SwingId or HG_ContactFrame after the swing has ended.
			target:SetAttribute("HG_ComboName", nil)
			target:SetAttribute("HG_SwingId", nil)
			target:SetAttribute("HG_ContactFrame", nil)
			target:SetAttribute("HG_ContactTime", nil)
			target:SetAttribute("HG_ComboHold", nil)
			target:SetAttribute("HG_ComboStageFrames", nil)
			target:SetAttribute("HG_ComboFollowFrame", nil)
			target:SetAttribute("HG_ComboLoop", nil)
			-- Pass 7 round 19: idle also clears the per-stage swing data that PickaxeSwing writes.
			target:SetAttribute("HG_SwingStage", nil)
			target:SetAttribute("HG_ComboFollowTime", nil)
			target:SetAttribute("HG_SwingFrames", nil)
			target:SetAttribute("HG_SwingHoldFrames", nil)
			target:SetAttribute("HG_SwingStageFrames", nil)
			target:SetAttribute("HG_SwingStartWall", nil)
		end
	end
end

print("[Swing] pattern: " .. PickaxeClip.describePattern())
publishPattern(0, "idle", false)

-- Pass 9 round 1: Boofy's HUD panels mark PlayerGui with EdgeMenu; a panel tap is not a swing.
local function edgeMenuOpen(): boolean
	local mode = playerGui and playerGui:GetAttribute("EdgeMenu")
	return mode ~= nil and mode ~= false and mode ~= ""
end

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

local startPatternLoop, stopPatternLoop

local held = nil
local serial = 0
local function stopHold(cancel)
	local press = held
	held = nil
	if press and cancel then press.cancelled = true end
end

local function blocked()
	return edgeMenuOpen() or GuiService.MenuIsOpen or UserInput:GetFocusedTextBox() ~= nil
end

local function canContinue(press)
	local ch = player.Character
	local hum = ch and ch:FindFirstChildOfClass("Humanoid")
	local rock = press.rock
	return not blocked() and ch == press.character and hum and hum.Health > 0
		and not hum.Sit and not hum.PlatformStand and press.tool.Parent == ch
		and press.tool.Enabled and press.tool:FindFirstChild("Handle") ~= nil
		and (not rock or (rock:IsDescendantOf(workspace) and not rock:GetAttribute("Spent")))
end

local function startStrike(stage: number, press)
	local tool = toolOnCharacter()
	local repeating = press and press.rock ~= nil
	local ch = player.Character
	-- Pass 40 round 7: a non-Instance player.Character must not be walked for its Humanoid.
	if ch ~= nil and typeof(ch) ~= "Instance" then
		ch = nil
	end
	local hum = ch and ch:FindFirstChildOfClass("Humanoid")
	-- Pass 8 round 6: a dead/NaN health body or a seated/ragdolled body must not start a swing.
	if not hum or (type(hum.Health) == "number" and not (hum.Health > 0)) or hum.Sit == true or hum.PlatformStand == true then
		PickaxeClip.patternReset(pattern)
		stopPatternLoop()
		publishPattern(0, "idle", false)
		return
	end
	-- Pass 27 round 15: a non-number Health body must not start a swing.
	if hum and type(hum.Health) ~= "number" then
		PickaxeClip.patternReset(pattern)
		stopPatternLoop()
		publishPattern(0, "idle", false)
		return
	end
	-- Pass 23 round 20: an infinite Health body must not start a swing.
	if hum and type(hum.Health) == "number" and math.abs(hum.Health) == math.huge then
		PickaxeClip.patternReset(pattern)
		stopPatternLoop()
		publishPattern(0, "idle", false)
		return
	end
	startPatternLoop()
	local row = PickaxeClip.strike(stage)
	local tier = pickTier()
	local camera = workspace.CurrentCamera
	-- Pass 42 round 1: a non-Instance CurrentCamera must not be read for CFrame.
	if camera ~= nil and typeof(camera) ~= "Instance" then
		camera = nil
	end
	local rawAim = if camera then camera.CFrame.LookVector else Vector3.new(0, 0, -1)
	-- Pass 8 round 8: a NaN or zero camera look vector must fall back to a safe forward aim.
	local aim = rawAim
	if typeof(aim) ~= "Vector3" or aim.X ~= aim.X or aim.Y ~= aim.Y or aim.Z ~= aim.Z or aim.Magnitude < 0.1 then
		aim = Vector3.new(0, 0, -1)
	end
	-- Pass 10 round 8: an infinite camera look vector must also fall back before faceAim.
	if aim.X == math.huge or aim.X == -math.huge or aim.Y == math.huge or aim.Y == -math.huge or aim.Z == math.huge or aim.Z == -math.huge then
		aim = Vector3.new(0, 0, -1)
	end
	-- PASS 337: face the body along the flat camera aim before the swing, so the torso faces the
	-- seam the hit uses (Play shot 11 had body dot seam -0.1653 while camera aim dot seam was 0.94).
	PickaxeSwing.faceAim(ch, aim)
	publishPattern(stage, "active", false)
	print(string.format("[Swing] click %d/%d %s (%s): %d frames at %d fps, contact frame %d at %.4f s (one hit)",
		stage, PickaxeClip.PATTERN_COUNT, row.name, row.id, row.frames, PickaxeClip.FPS,
		row.contactFrame, row.contactTime))
	-- the arc vector the server tests the seam against, on the record in the log
	print(string.format("[Swing] arc aim %.2f,%.2f,%.2f tier %d reach %.1f", aim.X, aim.Y, aim.Z, tier, reachNow()))
	local sent = false
	-- Pass 136: the arm starts on the tap, but the blow waits for the contact frame recorded in the strike row.
	swingArm(function()
		if sent then
			return
		end
		-- Pass 4 round 13: the contact callback cannot send a blow after death or a character swap.
		local live = player.Character
		-- Pass 42 round 4: a non-Instance live character must not be walked at contact.
		if live ~= nil and typeof(live) ~= "Instance" then
			live = nil
		end
		local liveHum = live and live:FindFirstChildOfClass("Humanoid")
		if live ~= ch or not liveHum or (type(liveHum.Health) == "number" and liveHum.Health <= 0) then
			return
		end
		-- Pass 9 round 6: NaN health at contact is not a living body either; do not send the blow.
		if type(liveHum.Health) == "number" and not (liveHum.Health > 0) then
			return
		end
		-- Pass 29 round 17: a non-number or infinite Health at contact must not send the blow.
		if type(liveHum.Health) ~= "number" or math.abs(liveHum.Health) == math.huge then
			return
		end
		-- Pass 10 round 10: a body that sits or ragdolls mid-swing does not send the contact blow.
		if liveHum.Sit == true or liveHum.PlatformStand == true then
			return
		end
		-- Pass 9 round 2: if a HUD panel opened after the tap, the contact blow is cancelled too.
		-- A quick tap finishes its first stroke. A released repeat never
		-- sends another hit, even if released between windup and contact.
		if blocked() or toolOnCharacter() ~= tool or not tool or not tool.Enabled then return end
		if press and (press.cancelled or (repeating and held ~= press) or not canContinue(press)) then return end
		sent = true
		local target, where = seamAhead(aim)
		print(string.format("[Swing] sent at stage %d contact frame %d (%.4f s): aim %.2f,%.2f,%.2f, target %s (%s)",
			stage, row.contactFrame, row.contactTime, aim.X, aim.Y, aim.Z, target, where))
		local ev = liveSwingRemote()
		if ev then
			if press and held == press then
				serial += 1
				press.request = serial
				press.contactTime = row.contactTime
				ev:FireServer(aim, serial, press.rock, repeating)
			else
				ev:FireServer(aim)
			end
		else
			print("[Swing] no Swing remote: MineLifeRemotes is missing, so this blow cannot land")
		end
	end)
end

local function swingGap(): number
	local tool = toolOnCharacter()
	local fromTool = tool and tool:GetAttribute("Cooldown")
	-- Pass 43 round 1: an infinite tool Cooldown must not freeze the swing gap.
	if type(fromTool) == "number" and fromTool == fromTool and fromTool > 0 and math.abs(fromTool) ~= math.huge then
		return fromTool
	end
	local record = PickaxeTiers.forPick(pickTier())
	local gap = record and record.gap
	-- Pass 43 round 2: a NaN or infinite tier gap must not reach the swing cooldown.
	if type(gap) == "number" and gap == gap and gap > 0 and math.abs(gap) ~= math.huge then
		return gap
	end
	-- Pass 43 round 3: a non-number, NaN or non-positive HIT_INTERVAL must fall back to 0.66.
	local base = PickaxeTiers.HIT_INTERVAL
	if type(base) ~= "number" or base ~= base or base <= 0 or math.abs(base) == math.huge then
		return 0.66
	end
	return PickaxeTiers.HIT_INTERVAL or 0.66
end

local function swing(press)
	-- Pass 9 round 1: an open HUD panel owns the click or tap; never swing or reset the pattern behind it.
	if edgeMenuOpen() then
		return
	end
	local ch = player.Character
	-- Pass 40 round 8: a non-Instance player.Character must not be walked for its Humanoid.
	if ch ~= nil and typeof(ch) ~= "Instance" then
		ch = nil
	end
	local hum = ch and ch:FindFirstChildOfClass("Humanoid")
	-- Pass 8 round 6: dead/NaN health and seated/ragdolled input must do nothing before the pattern advances.
	if not hum or (type(hum.Health) == "number" and not (hum.Health > 0)) then
		return
	end
	-- Pass 29 round 16: a non-number, NaN or infinite Health must not advance the pattern.
	local liveHealth = hum.Health
	if type(liveHealth) ~= "number" or liveHealth ~= liveHealth or math.abs(liveHealth) == math.huge then
		return
	end
	if hum.Sit == true or hum.PlatformStand == true then
		return
	end
	-- Master's rule: a bare hand does nothing without a pickaxe in hand.
	if not toolOnCharacter() then
		print("[Swing] no pickaxe in hand: bare hand does nothing")
		PickaxeClip.patternReset(pattern)
		stopPatternLoop()
		publishPattern(0, "idle", false)
		return
	end
	local now = os.clock()
	if now < nextSwingAt then
		print(string.format("[Swing] click ignored: pick cooldown %.2f s left", nextSwingAt - now))
		return
	end
	local action, stage = PickaxeClip.patternTap(pattern)
	if action == "start" then
		nextSwingAt = now + swingGap()
		startStrike(stage, press)
		return true
	else
		print(string.format("[Swing] tap during swing stage %d: ignored; one click plays one hit", stage))
	end
end

-- Pass 171: the pattern clock is connected only while a swing is running and until the pattern is back at
-- straight down or reset by the 1.0 s pause. patternStep already answers idle when there is nothing to do.
local patternConn = nil

stopPatternLoop = function()
	if patternConn then
		patternConn:Disconnect()
		patternConn = nil
	end
end

local function patternBeat(dt)
	-- Server confirmation and network delay during a hold are not an idle pause.
	if held and pattern.activeStage == 0 then pattern.idle = 0 end
	local action, _stage, fromStage = PickaxeClip.patternStep(pattern, dt)
	if action == "end" then
		publishPattern(0, "idle", false)
		print(string.format("[Swing] click %d/%d ended: one hit complete, next click is stage %d",
			fromStage, PickaxeClip.PATTERN_COUNT, pattern.nextStage))
	elseif action == "reset" then
		publishPattern(0, "idle", false)
		print("[Swing] pattern reset to straight down after a pause")
	end
	local press = held
	if press then
		local now = os.clock()
		if not canContinue(press) or now > press.deadline then
			stopHold(true)
		elseif not press.waiting and pattern.activeStage == 0 and now >= nextSwingAt and now >= press.startAt then
			-- A single outstanding hit per press. A lost reply times out instead
			-- of building up swings during a connection stall.
			press.waiting = true
			press.deadline = now + 5
			if not swing(press) then stopHold(true) end
		end
	end
	if not held and pattern.activeStage == 0 and pattern.nextStage == 1 then
		stopPatternLoop()
	end
end

startPatternLoop = function()
	if not patternConn then
		patternConn = RunService.Heartbeat:Connect(patternBeat)
	end
end

-- Pass 171: CorePop flashes are two pooled Neon balls in one folder; a drop moves a free slot instead of
-- creating and destroying a Part, and a token keeps an older hide from closing a newer flash.
local CORE_SLOTS = 2
local CORE_PARK = CFrame.new(0, -500, 0)
local corePool = nil
local nextCore = 0

-- Pass 7 round 17: a pool with a destroyed slot part must be rebuilt, not reused.
local function corePoolIntact(): boolean
	if not corePool or #corePool.slots ~= CORE_SLOTS then
		return false
	end
	for _, slot in ipairs(corePool.slots) do
		if not slot.part or not slot.part.Parent then
			return false
		end
	end
	return true
end

local function ensureCorePool()
	local folder = workspace:FindFirstChild("HG_CorePool")
	if corePool and folder == corePool.folder and corePoolIntact() then
		return corePool
	end
	if not folder then
		folder = Instance.new("Folder")
		folder.Name = "HG_CorePool"
		folder.Parent = workspace
	end
	-- Pass 19 round 19: reuse existing HG_CoreFlash parts in HG_CorePool before creating new ones.
	local existing = {}
	for _, child in ipairs(folder:GetChildren()) do
		if child.Name == "HG_CoreFlash" and child:IsA("BasePart") then
			table.insert(existing, child)
		end
	end
	local made = { folder = folder, slots = {} }
	for i = 1, CORE_SLOTS do
		local flash = existing[i]
		if not flash then
			flash = Instance.new("Part")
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
		end
		table.insert(made.slots, { part = flash, token = 0, tween = nil })
	end
	for i = CORE_SLOTS + 1, #existing do
		existing[i]:Destroy()
	end
	corePool = made
	return made
end

-- Pass 3 round 12: put the pooled core flashes back in the park on death or respawn.
local function clearCoreFlashes()
	local made = corePool
	if not made then
		return
	end
	for _, slot in ipairs(made.slots) do
		if slot.tween then
			slot.tween:Cancel()
			slot.tween = nil
		end
		slot.token += 1
		-- Pass 7 round 18: a destroyed pooled part must not be written on death or respawn.
		if slot.part and slot.part.Parent then
			slot.part.Transparency = 1
			slot.part.CFrame = CORE_PARK
		end
	end
end

local function popFlash(at, rank)
	-- Pass 4 round 11: a malformed CorePop payload is ignored before any pooled flash moves.
	if typeof(at) ~= "Vector3" then
		return
	end
	-- Pass 6 round 6: a malformed CorePop rank is ignored before the flash reads its colour.
	if typeof(rank) ~= "Color3" then
		return
	end
	-- Pass 22 round 16: a NaN or infinite rank channel must not become a NaN flash colour.
	if rank.R ~= rank.R or rank.G ~= rank.G or rank.B ~= rank.B
		or math.abs(rank.R) == math.huge or math.abs(rank.G) == math.huge or math.abs(rank.B) == math.huge then
		return
	end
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
		-- Pass 9 round 10: a destroyed pooled flash must not be written by the late hide.
		if slot.token == token then
			-- Pass 9 round 10: a destroyed pooled flash must not be written by the late hide.
			if flash and flash.Parent then
				flash.Transparency = 1
				flash.CFrame = CORE_PARK
			end
		end
	end)
end

local mineRemoteConnections = {}
local boundRemotesFolder = nil

local function disconnectMineRemotes()
	for _, connection in ipairs(mineRemoteConnections) do
		pcall(function()
			connection:Disconnect()
		end)
	end
	table.clear(mineRemoteConnections)
end

-- Pass 3 round 13: follow a rebuilt MineLifeRemotes folder and rebind Impact, CorePop and Pickup once.
local function bindMineRemotes(folder)
	-- Pass 46 round 03: a non-Instance folder must not be bound or read with :IsA.
	if folder ~= nil and typeof(folder) ~= "Instance" then
		return
	end
	folder = folder or ReplicatedStorage:FindFirstChild("MineLifeRemotes")
	-- Pass 6 round 8: a same-named child that is not a Folder must not be bound as the remotes folder.
	if folder and not folder:IsA("Folder") then
		return
	end
	if not folder or folder == boundRemotesFolder then
		return
	end
	disconnectMineRemotes()
	boundRemotesFolder = folder
	local impact = folder:WaitForChild("Impact", 20)
	-- Pass 7 round 15: a same-named non-RemoteEvent child has no OnClientEvent.
	if impact and impact:IsA("RemoteEvent") then
		table.insert(mineRemoteConnections, impact.OnClientEvent:Connect(function(_at, _tier, _trail, breaking)
			if breaking then
				-- pass 153: the shard count pops once, on the break only, and nothing else on screen moves
				local pop = _G.HG_WalletPop
				if type(pop) == "function" then
					pcall(pop, "Shards")
				end
			end
		end))
	end
	local pop = folder:WaitForChild("CorePop", 20)
	if pop and pop:IsA("RemoteEvent") then
		table.insert(mineRemoteConnections, pop.OnClientEvent:Connect(popFlash))
	end
	local pickup = folder:WaitForChild("Pickup", 20)
	if pickup and pickup:IsA("RemoteEvent") then
		table.insert(mineRemoteConnections, pickup.OnClientEvent:Connect(function(rank, tier)
			-- Pass 4 round 11: a malformed Pickup payload is ignored before the hint reads its colour.
			if typeof(rank) ~= "Color3" then
				return
			end
			-- Pass 24 round 2: a rank colour with a non-finite channel must not reach the hint.
			if rank.R ~= rank.R or rank.G ~= rank.G or rank.B ~= rank.B
				or math.abs(rank.R) == math.huge or math.abs(rank.G) == math.huge or math.abs(rank.B) == math.huge then
				return
			end
			-- Pass 9 round 9: a Pickup without a core tier name is malformed too; do not log nil.
			if type(tier) ~= "string" or tier == "" then
				return
			end
			print("[Mining] picked up the " .. tostring(tier) .. " core")
			showPickupHint(rank)
		end))
	end
	local swing = folder:WaitForChild("Swing", 20)
	if swing and swing:IsA("RemoteEvent") then
		table.insert(mineRemoteConnections, swing.OnClientEvent:Connect(function(whoName, spot, took)
			-- Pass 8 round 13: ignore a malformed remote-swing echo before it is logged.
			-- Numeric replies belong only to the miner who sent the request.
			-- Keep legacy name/position broadcasts separate from this path.
			if type(whoName) == "number" then
				local request, rock, readyAt = whoName, spot, took
				local press = held
				if not press or request ~= press.request then return end
				if typeof(rock) ~= "Instance" or not rock:IsA("Model") or type(readyAt) ~= "number"
					or (press.rock and press.rock ~= rock) then
					stopHold(true)
					return
				end
				press.rock = rock
				press.request = nil
				press.waiting = false
				-- Schedule the windup so frame 7 lands after the server cooldown.
				press.startAt = os.clock() + math.max(0, readyAt - workspace:GetServerTimeNow()
					- press.contactTime + 1 / PickaxeClip.FPS)
				press.deadline = press.startAt + 5
				return
			end
			if type(whoName) ~= "string" or typeof(spot) ~= "Vector3" then
				return
			end
			print(string.format("[Swing] %s swung at %.0f,%.0f,%.0f hits %s",
				whoName, spot.X, spot.Y, spot.Z, tostring(took)))
		end))
	end
end

ensureCorePool()

if remotes then
	bindMineRemotes(remotes)
end
ReplicatedStorage.ChildAdded:Connect(function(child)
	if child.Name == "MineLifeRemotes" then
		bindMineRemotes(child)
	end
end)
ReplicatedStorage.ChildRemoved:Connect(function(child)
	if child == boundRemotesFolder then
		disconnectMineRemotes()
		boundRemotesFolder = nil
	end
end)

-- Pass 135: this block used to lerp Lighting.Brightness and Lighting.Ambient for the player below y -20, which
-- is a per-player light and one of the three client writers the survey found. The mine's mood is the server's
-- now: ZoneLight holds the fixed dark preset while a player is inside the workings, and every player sees it.

-- Pointer ownership lasts until release. Touch waits one contact interval
-- to distinguish a tap from a camera drag, without adding a screen button.
local TOUCH_TAP_SLOP = 18
local function beginPress(input, touch, promptedRock)
	if held or blocked() then return end
	local tool = toolOnCharacter()
	if not tool or not tool.Enabled then return end
	local point = input.Position
	if not promptedRock then
		for _,guiObject in playerGui:GetGuiObjectsAtPosition(point.X, point.Y) do
			if guiObject:IsA("GuiButton") or guiObject:IsA("TextBox") or guiObject:IsA("ScrollingFrame") then return end
		end
	end
	local now = os.clock()
	local press = {
		input = input, touch = touch, origin = point, tool = tool, character = player.Character,
		startAt = now + (if touch then PickaxeClip.strike(1).contactTime else 0),
		waiting = false, deadline = now + 5,
	}
	if promptedRock then
		-- The prompt already mined once. Wait a full interval and only
		-- continue on that same model, with the normal server checks.
		press.rock = promptedRock
		press.startAt = now + swingGap()
	end
	if not canContinue(press) then return end
	held = press
	startPatternLoop()
	if not touch and not promptedRock and pattern.activeStage == 0 and now >= nextSwingAt then
		press.waiting = true
		if not swing(press) then stopHold(true) end
	end
end

local function finishPress(input, cancelled)
	local press = held
	if not press then return end
	if press.touch then
		if input ~= press.input then return end
		cancelled = cancelled or (input.Position - press.origin).Magnitude > TOUCH_TAP_SLOP
	elseif input.UserInputType ~= Enum.UserInputType.MouseButton1 then
		return
	end
	local tap = press.touch and not press.waiting and not press.rock and not cancelled and canContinue(press)
	stopHold(cancelled)
	if tap then swing() end
end

local function onSwingAction(_name, state, input)
	if state == Enum.UserInputState.Cancel then
		stopHold(true)
	elseif input.UserInputType == Enum.UserInputType.MouseButton1 then
		if state == Enum.UserInputState.Begin then
			beginPress(input, false)
		elseif state == Enum.UserInputState.End then
			finishPress(input, false)
		end
	elseif state == Enum.UserInputState.Begin and not held and not blocked() then
		swing()
	end
	return Enum.ContextActionResult.Pass
end

ContextActionService:BindAction("HG_Swing", onSwingAction, false,
	Enum.UserInputType.MouseButton1, Enum.KeyCode.F, Enum.KeyCode.ButtonX, Enum.KeyCode.ButtonR2)

-- Roblox consumes presses on its built-in Mine prompt. Match the two
-- notifications from that input frame, in either order. A keyboard prompt,
-- an unrelated UI press or a different prompt cannot start a pointer hold.
local consumedPointer, minePrompt
local function pairPrompt()
	if not consumedPointer or not minePrompt then return end
	local input, rock = consumedPointer, minePrompt
	consumedPointer, minePrompt = nil, nil
	if input.UserInputState == Enum.UserInputState.Begin then
		beginPress(input, input.UserInputType == Enum.UserInputType.Touch, rock)
	end
end
UserInput.InputBegan:Connect(function(input, processed)
	if not processed or (input.UserInputType ~= Enum.UserInputType.Touch
		and input.UserInputType ~= Enum.UserInputType.MouseButton1) then return end
	consumedPointer = input
	pairPrompt()
	RunService.Heartbeat:Once(function() if consumedPointer == input then consumedPointer = nil end end)
end)
game:GetService("ProximityPromptService").PromptTriggered:Connect(function(prompt, who)
	if who ~= player or not prompt:GetAttribute("HG_MinePrompt") then return end
	local rock = prompt:FindFirstAncestorOfClass("Model")
	if not rock or not rock.Parent or rock.Parent.Name ~= "BETA_Nodes" then return end
	minePrompt = rock
	pairPrompt()
	RunService.Heartbeat:Once(function() if minePrompt == rock then minePrompt = nil end end)
end)

UserInput.TouchStarted:Connect(function(input, processed)
	if processed then return end
	if held and held.touch and held.input ~= input then
		stopHold(true) -- two-finger camera gesture
		return
	end
	beginPress(input, true)
end)
UserInput.TouchMoved:Connect(function(input)
	local press = held
	if press and input == press.input and (input.Position - press.origin).Magnitude > TOUCH_TAP_SLOP then
		stopHold(true)
	end
end)
-- A menu may consume the up event before the action binding sees it.
UserInput.InputEnded:Connect(function(input)
	finishPress(input, input.UserInputState == Enum.UserInputState.Cancel)
end)
local function cancelPress()
	stopHold(true)
end
UserInput.WindowFocusReleased:Connect(cancelPress)
UserInput.TextBoxFocused:Connect(cancelPress)
GuiService.MenuOpened:Connect(cancelPress)
playerGui:GetAttributeChangedSignal("EdgeMenu"):Connect(function()
	if edgeMenuOpen() then cancelPress() end
end)

local swingResult = Instance.new("BindableEvent")
swingResult.Name = "HG_SwingTestResult"
swingResult.Parent = ReplicatedStorage

local function cameraReport()
	local cam = workspace.CurrentCamera
	-- Pass 40 round 3: a non-Instance CurrentCamera must not be read for its camera subject.
	if cam ~= nil and typeof(cam) ~= "Instance" then
		cam = nil
	end
	local ch = player.Character
	-- Pass 42 round 2: a non-Instance character must not be read for its root.
	if ch ~= nil and typeof(ch) ~= "Instance" then
		ch = nil
	end
	local root = ch and ch:FindFirstChild("HumanoidRootPart")
	-- Pass 25 round 11: a non-BasePart root must not be cast for its Position.
	if root and not root:IsA("BasePart") then
		root = nil
	end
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

-- Tool.Activated also fires for pointer taps, including mobile release.
-- Keep tool lifecycle here and let only the input handlers start swings.
local hooked: { [Instance]: boolean } = setmetatable({}, { __mode = "k" }) :: any

local function hookTool(tool: Instance)
	-- Pass 40 round 10: a non-Instance tool must not call :IsA.
	if typeof(tool) ~= "Instance" then
		return
	end
	if not tool:IsA("Tool") or hooked[tool] then
		return
	end
	hooked[tool] = true
	local asTool = tool :: Tool
	asTool.Equipped:Connect(function()
		if tool:GetAttribute("ToolId") ~= "pickaxe" then
			return
		end
		cancelPress()
		-- A fresh equip always starts the pattern at straight down (click 1).
		PickaxeClip.patternReset(pattern)
		stopPatternLoop()
		publishPattern(0, "idle", false)
		nextSwingAt = 0
		local mark = tool:FindFirstChild("toolanim")
		print(string.format("[Swing] %s equipped, pattern reset to straight down, swing mark %s", tool.Name,
			if mark and mark:IsA("StringValue") then mark.Value else "none, the Animator clip swings the arm"))
	end)
	asTool.Unequipped:Connect(function()
		if held and held.tool == tool then cancelPress() end
		if tool:GetAttribute("ToolId") ~= "pickaxe" then
			return
		end
		-- keep the hook: the connection still exists after a re-equip, so clearing it here would connect
		-- Activated twice and fire two swings on one click. Reset the pattern so the first click after the
		-- re-equip starts at straight down again.
		PickaxeClip.patternReset(pattern)
		stopPatternLoop()
		publishPattern(0, "idle", false)
		nextSwingAt = 0
		print(string.format("[Swing] %s put away", tool.Name))
	end)
	print(string.format("[Swing] tool hooked: %s, Handle %s, RequiresHandle %s", tool.Name,
		tostring(tool:FindFirstChild("Handle") ~= nil), tostring(asTool.RequiresHandle)))
end

local bpConn = nil
local bpRetry = 0
local watchedChar = nil
local charConn = nil

local function watchTools()
	local ch = player.Character
	-- Pass 40 round 9: a non-Instance player.Character must not be walked for tools.
	if ch ~= nil and typeof(ch) ~= "Instance" then
		ch = nil
	end
	if not ch then
		return
	end
	for _, c in ipairs(ch:GetChildren()) do
		if c:IsA("Tool") then
			hookTool(c)
		end
	end
	if watchedChar ~= ch then
		watchedChar = ch
		if charConn then
			charConn:Disconnect()
		end
		charConn = ch.ChildAdded:Connect(function(c)
			if c:IsA("Tool") then
				task.defer(hookTool, c)
			end
		end)
	end
	local bp = player:FindFirstChildOfClass("Backpack")
	bpRetry += 1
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
	else
		local token = bpRetry
		task.delay(0.5, function()
			if token ~= bpRetry then
				return
			end
			watchTools()
		end)
	end
end

watchTools()
player.CharacterAdded:Connect(function(char)
	cancelPress()
	clearPickupHint()
	clearCoreFlashes()
	PickaxeClip.patternReset(pattern)
	stopPatternLoop()
	publishPattern(0, "idle", false)
	nextSwingAt = 0
	task.wait(0.6)
	if player.Character ~= char then
		return
	end
	watchTools()
end)
player.CharacterRemoving:Connect(function()
	cancelPress()
	clearPickupHint()
	clearCoreFlashes()
	-- Pass 6 round 7: a dying body resets the swing pattern and stops the pattern loop at once.
	PickaxeClip.patternReset(pattern)
	stopPatternLoop()
	publishPattern(0, "idle", false)
	nextSwingAt = 0
end)

return "MineLifeClient ready"
