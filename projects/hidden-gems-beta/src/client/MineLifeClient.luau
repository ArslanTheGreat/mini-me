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
	-- Pass 11 round 12: NaN Mine_Health falls back to full.
	if h ~= h then h = 100 end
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
	local width = camera and camera.ViewportSize.X or 0
	if type(width) ~= "number" or width <= 0 then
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
	if ch then
		for _, child in ipairs(ch:GetChildren()) do
			if child:IsA("Tool") and child:GetAttribute("ToolId") == "pickaxe" then
				local key = child:GetAttribute("Tier")
				if type(key) == "string" and type(PickaxeTiers.byKey) == "function" then
					local record = PickaxeTiers.byKey(key)
					if record and type(record.pick) == "number" then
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
	-- Pass 11 round 9: a non-finite or below-1 saved pick falls back to tier 1.
	if not (p >= 1) or p == math.huge then
		return 1
	end
	return math.clamp(math.floor(p), 1, PickaxeTiers.MAX_TIER)
end

-- A real R6 swing: Shared/PickaxeSwing writes the R6 Right Shoulder on the 30 fps clip clock.
local function swingArm(onImpact)
	local ch = player.Character
	return PickaxeSwing.play(ch, "swing", onImpact)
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
		-- Pass 13 round 12: a disabled pickaxe is bare-hand: no swing.
		if child:IsA("Tool") and child:GetAttribute("ToolId") == "pickaxe" and child.Enabled ~= false then
			-- Pass 6 round 5: a pickaxe without a Handle BasePart cannot swing; bare hand does nothing.
			local handle = child:FindFirstChild("Handle")
			if handle and handle:IsA("BasePart") then
				-- Pass 14 round 15: a hidden handle is not a visible pickaxe in hand.
				if (handle.Transparency or 0) < 1 and (handle.LocalTransparencyModifier or 0) < 1 then
					return child
				end
			end
		end
	end
	return nil
end

local function reachNow(): number
	local tool = toolOnCharacter()
	local r = tool and tool:GetAttribute("Reach")
	if type(r) == "number" and r > 0 and r == r and math.abs(r) ~= math.huge then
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

-- The swing rule is one hit per click: the swing type follows a repeating three-swing pattern in PickaxeClip:
-- click 1 straight down, click 2 left diagonal, click 3 right diagonal, click 4 straight down again.
-- Each click plays one full swing and never chains into a second hit. Extra taps during a swing are
-- ignored. The pattern resets to straight down after the third click, after a 1.0 s pause with no click,
-- and on respawn or re-equip. Damage and dig still land only from the contact callback.
local pattern = PickaxeClip.newPattern()
local nextSwingAt = 0

local function publishPattern(stage: number, phase: string, buffered: boolean)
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

local function startStrike(stage: number)
	local ch = player.Character
	local hum = ch and ch:FindFirstChildOfClass("Humanoid")
	-- Pass 8 round 6: a dead/NaN health body or a seated/ragdolled body must not start a swing.
	if not hum or (type(hum.Health) == "number" and not (hum.Health > 0)) or hum.Sit == true or hum.PlatformStand == true then
		PickaxeClip.patternReset(pattern)
		stopPatternLoop()
		publishPattern(0, "idle", false)
		-- Pass 16 round 16: an early refusal must not leave a click cooldown behind.
		nextSwingAt = 0
		return
	end
	-- Pass 16 round 8: a non-nil SeatPart refuses the strike even when Sit has not flipped yet.
	if hum.SeatPart ~= nil then
		PickaxeClip.patternReset(pattern)
		stopPatternLoop()
		publishPattern(0, "idle", false)
		-- Pass 17 round 9: a refused SeatPart strike must not leave the click cooldown behind.
		nextSwingAt = 0
		return
	end
	startPatternLoop()
	local row = PickaxeClip.strike(stage)
	local tier = pickTier()
	local camera = workspace.CurrentCamera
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
	-- Pass 15 round 14: huge finite aim components can overflow Magnitude to infinity; fall back before faceAim.
	local aimMag = aim.Magnitude
	if not (aimMag >= 0.1) or aimMag == math.huge or aimMag ~= aimMag then
		aim = Vector3.new(0, 0, -1)
	end
	-- PASS 337: face the body along the flat camera aim before the swing, so the torso faces the
	-- seam the hit uses (Play shot 11 had body dot seam -0.1653 while camera aim dot seam was 0.94).
	-- Pass 16 round 19: a refused aim means the body cannot face the seam; cancel before the pattern starts.
	if not PickaxeSwing.faceAim(ch, aim) then
		PickaxeClip.patternReset(pattern)
		stopPatternLoop()
		publishPattern(0, "idle", false)
		nextSwingAt = 0
		return
	end
	publishPattern(stage, "active", false)
	print(string.format("[Swing] click %d/%d %s (%s): %d frames at %d fps, contact frame %d at %.4f s (one hit)",
		stage, PickaxeClip.PATTERN_COUNT, row.name, row.id, row.frames, PickaxeClip.FPS,
		row.contactFrame, row.contactTime))
	-- the arc vector the server tests the seam against, on the record in the log
	print(string.format("[Swing] arc aim %.2f,%.2f,%.2f tier %d reach %.1f", aim.X, aim.Y, aim.Z, tier, reachNow()))
	local sent = false
	-- Pass 136: the arm starts on the tap, but the blow waits for the contact frame recorded in the strike row.
	local swingLength = swingArm(function()
		if sent then
			return
		end
		-- Pass 4 round 13: the contact callback cannot send a blow after death or a character swap.
		local live = player.Character
		local liveHum = live and live:FindFirstChildOfClass("Humanoid")
		if live ~= ch or not liveHum or (type(liveHum.Health) == "number" and liveHum.Health <= 0) then
			return
		end
		-- Pass 14 round 18: a non-number or infinite Health at contact is not a living body.
		if type(liveHum.Health) ~= "number" or liveHum.Health == math.huge or liveHum.Health == -math.huge then
			return
		end
		-- Pass 9 round 6: NaN health at contact is not a living body either; do not send the blow.
		if type(liveHum.Health) == "number" and not (liveHum.Health > 0) then
			return
		end
		-- Pass 10 round 10: a body that sits or ragdolls mid-swing does not send the contact blow.
		if liveHum.Sit == true or liveHum.PlatformStand == true then
			return
		end
		-- Pass 16 round 8: a non-nil SeatPart cancels the contact blow even when Sit has not flipped yet.
		if liveHum.SeatPart ~= nil then
			return
		end
		-- Pass 9 round 2: if a HUD panel opened after the tap, the contact blow is cancelled too.
		if edgeMenuOpen() then
			return
		end
		-- Pass 14 round 20: a pickaxe disabled, hidden or unequipped before contact cancels the blow.
		if not toolOnCharacter() then
			print("[Swing] pickaxe no longer usable at contact: blow cancelled")
			return
		end
		sent = true
		local target, where = seamAhead(aim)
		print(string.format("[Swing] sent at stage %d contact frame %d (%.4f s): aim %.2f,%.2f,%.2f, target %s (%s)",
			stage, row.contactFrame, row.contactTime, aim.X, aim.Y, aim.Z, target, where))
		local ev = liveSwingRemote()
		if ev then
			-- Pass 16 round 18: a failing Swing remote must not throw out of the contact callback.
			local okSend, errSend = pcall(function()
				ev:FireServer(aim)
			end)
			if not okSend then
				print("[Swing] Swing remote failed: " .. tostring(errSend))
			end
		else
			print("[Swing] no Swing remote: MineLifeRemotes is missing, so this blow cannot land")
		end
	end)
	-- Pass 17 round 11: a non-number or infinite swing length is a refused play; normalize it so the rollback runs.
	if type(swingLength) ~= "number" or swingLength ~= swingLength or math.abs(swingLength) == math.huge then
		swingLength = 0
	end
	-- Pass 16 round 15: a refused R6 play must not consume the pattern stage or the click cooldown.
	if not swingLength or swingLength <= 0 then
		PickaxeClip.patternReset(pattern)
		stopPatternLoop()
		publishPattern(0, "idle", false)
		nextSwingAt = 0
		return
	end
end

local function swingGap(): number
	local tool = toolOnCharacter()
	local fromTool = tool and tool:GetAttribute("Cooldown")
	-- Pass 11 round 10: an infinite Cooldown must not block every swing for ever.
	if fromTool == math.huge or fromTool == -math.huge then
		fromTool = nil
	end
	if type(fromTool) == "number" and fromTool > 0 then
		return fromTool
	end
	local record = PickaxeTiers.forPick(pickTier())
	local gap = record and record.gap
	-- Pass 14 round 19: an infinite or NaN tier gap would set nextSwingAt to infinity and block all clicks.
	if type(gap) == "number" and (gap == math.huge or gap == -math.huge or gap ~= gap) then
		gap = nil
	end
	if type(gap) == "number" and gap > 0 then
		return gap
	end
	-- Pass 15 round 17: a non-positive, NaN or infinite HIT_INTERVAL must not remove the swing cooldown.
	local fallback = tonumber(PickaxeTiers.HIT_INTERVAL)
	if not fallback or fallback ~= fallback or fallback <= 0 or fallback == math.huge then
		return 0.66
	end
	return PickaxeTiers.HIT_INTERVAL or 0.66
end

local function swing()
	-- Pass 9 round 1: an open HUD panel owns the click or tap; never swing or reset the pattern behind it.
	if edgeMenuOpen() then
		return
	end
	local ch = player.Character
	local hum = ch and ch:FindFirstChildOfClass("Humanoid")
	-- Pass 8 round 6: dead/NaN health and seated/ragdolled input must do nothing before the pattern advances.
	if not hum or (type(hum.Health) == "number" and not (hum.Health > 0)) then
		return
	end
	-- Pass 14 round 17: non-number or infinite Health is not a living body before a click.
	if type(hum.Health) ~= "number" or hum.Health == math.huge or hum.Health == -math.huge then
		return
	end
	if hum.Sit == true or hum.PlatformStand == true then
		return
	end
	-- Pass 16 round 8: a non-nil SeatPart refuses the click even when Sit has not flipped yet.
	if hum.SeatPart ~= nil then
		return
	end
	-- Master's rule: a bare hand does nothing without a pickaxe in hand.
	if not toolOnCharacter() then
		print("[Swing] no pickaxe in hand: bare hand does nothing")
		PickaxeClip.patternReset(pattern)
		stopPatternLoop()
		publishPattern(0, "idle", false)
		-- Pass 17 round 10: a bare-hand click must not leave a stale cooldown behind.
		nextSwingAt = 0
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
		startStrike(stage)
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
	local action, _stage, fromStage = PickaxeClip.patternStep(pattern, dt)
	if action == "end" then
		publishPattern(0, "idle", false)
		print(string.format("[Swing] click %d/%d ended: one hit complete, next click is stage %d",
			fromStage, PickaxeClip.PATTERN_COUNT, pattern.nextStage))
	elseif action == "reset" then
		publishPattern(0, "idle", false)
		print("[Swing] pattern reset to straight down after a pause")
	end
	if pattern.activeStage == 0 and pattern.nextStage == 1 then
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
	-- Pass 11 round 11: a NaN or infinite CorePop point must be ignored too.
	if at.X ~= at.X or at.Y ~= at.Y or at.Z ~= at.Z
		or at.X == math.huge or at.X == -math.huge or at.Y == math.huge or at.Y == -math.huge
		or at.Z == math.huge or at.Z == -math.huge then
		return
	end
	-- Pass 6 round 6: a malformed CorePop rank is ignored before the flash reads its colour.
	if typeof(rank) ~= "Color3" then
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

-- Pass 109: one input path. A tap anywhere, a mouse click, F and the gamepad X all land in the same
-- handler. The old path listened on UserInputService and returned when `processed` was true, so any tap
-- the camera or the HUD had already eaten never reached the swing. That is why it felt dead.
-- Pass 3 round 14: a touch swings on release only when it was a tap, not when it dragged the camera.
local TOUCH_TAP_SLOP = 18
local touchStart = nil
local touchInput = nil

local function onSwingAction(_name: string, state: Enum.UserInputState, input)
	if state == Enum.UserInputState.Begin then
		if input and input.UserInputType == Enum.UserInputType.Touch then
			-- Pass 9 round 3: a touch that starts on an open HUD panel is not a swing tap, even if the panel closes first.
			if edgeMenuOpen() then
				touchStart = nil
				touchInput = nil
				return Enum.ContextActionResult.Pass
			end
			touchStart = input.Position
			touchInput = input
			return Enum.ContextActionResult.Pass
		end
		swing()
	elseif state == Enum.UserInputState.End then
		-- Pass 4 round 12: only the touch that began the tap can end it.
		if touchStart and (not touchInput or input == touchInput) then
			local moved = if input and input.Position then (input.Position - touchStart).Magnitude else math.huge
			touchStart = nil
			touchInput = nil
			if moved <= TOUCH_TAP_SLOP then
				swing()
			end
		end
	elseif state == Enum.UserInputState.Cancel then
		if not touchInput or input == touchInput then
			touchStart = nil
			touchInput = nil
		end
	end
	-- Pass, not Sink: the camera keeps its drag, and a tap swings as well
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
	-- Pass 15 round 15: a ToolId swap or late ToolId must reset the pattern to straight down at once.
	tool:GetAttributeChangedSignal("ToolId"):Connect(function()
		-- Pass 16 round 17: stop a live R6 swing arm when the ToolId changes.
		local liveChar = player.Character
		if liveChar then
			PickaxeSwing.stop(liveChar)
		end
		PickaxeClip.patternReset(pattern)
		stopPatternLoop()
		publishPattern(0, "idle", false)
		nextSwingAt = 0
	end)
	asTool.Activated:Connect(function()
		if tool:GetAttribute("ToolId") == "pickaxe" then
			swing()
		end
	end)
	asTool.Equipped:Connect(function()
		if tool:GetAttribute("ToolId") ~= "pickaxe" then
			return
		end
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
	clearPickupHint()
	clearCoreFlashes()
	PickaxeClip.patternReset(pattern)
	stopPatternLoop()
	publishPattern(0, "idle", false)
	nextSwingAt = 0
	task.wait(0.6)
	-- Pass 15 round 16: a dead or invalid body after the settle wait must not rehook tools.
	local hum = char and char:FindFirstChildOfClass("Humanoid")
	if not hum or type(hum.Health) ~= "number" or hum.Health <= 0 or hum.Health ~= hum.Health or hum.Health == math.huge or hum.Health == -math.huge then
		return
	end
	if player.Character ~= char then
		return
	end
	watchTools()
end)
player.CharacterRemoving:Connect(function()
	clearPickupHint()
	clearCoreFlashes()
	-- Pass 6 round 7: a dying body resets the swing pattern and stops the pattern loop at once.
	PickaxeClip.patternReset(pattern)
	stopPatternLoop()
	publishPattern(0, "idle", false)
	nextSwingAt = 0
end)

return "MineLifeClient ready"
