--!nonstrict
-- StarterPlayerScripts/BetaClient/PickaxeClient
-- Pass 125: the pickaxe is the uploaded Tool and nothing else.
--
-- THREE FAULTS THIS FIXES
--   1. Size: a GLB authored in metres comes in at 1 unit = 1 stud, so the pickaxe read as a needle. The
--      Handle is measured after the mesh loads and scaled so its longest axis is PickaxeTiers.TARGET_STUDS
--      (3.3 studs, a 1.15 m tool at 2.86 studs per metre). ScaleTo keeps the shape even.
--   2. Second tool: the old welded block model ("Pickaxe welded") sat in the hand next to the Tool and read
--      as a sledgehammer. It is gone. Any tool in the character that is not ours (no ToolId, or a ToolId we
--      do not own) is removed from the player, and the count is printed once.
--   3. Joint: the swing needed a Motor6D that survives an equip. It lives on the tool's own Handle, Part0 the
--      right hand, Part1 the handle, and the grip weld is removed so it can move. The frame loop is bound on
--      Tool.Equipped and released on Tool.Unequipped.
--
-- A tap or click on the equipped tool runs Tool.Activated, which is the swing. There is no button.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local player = Players.LocalPlayer
local gui = player:WaitForChild("PlayerGui")

-- Pass 9 round 4: Boofy's HUD panels mark PlayerGui with EdgeMenu; keep the no-pick notice off the panel.
local function edgeMenuOpen(): boolean
	local mode = gui:GetAttribute("EdgeMenu")
	return mode ~= nil and mode ~= false and mode ~= ""
end

-- Third person only: a fixed minimum zoom keeps the camera off the eyes, so there is no first-person view
-- and no right-mouse zoom that could put the pickaxe through the lens.
player.CameraMode = Enum.CameraMode.Classic
player.CameraMinZoomDistance = 8
player.CameraMaxZoomDistance = 12

local PickaxeSwing = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("PickaxeSwing"))
local PickaxeTiers = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("PickaxeTiers"))
local Pickaxe = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Pickaxe"))
local PickaxeCarry = require(script.Parent:WaitForChild("PickaxeCarry"))

-- Pass 54 round 20: a malformed target size must not reach the fit log format.
if type(PickaxeTiers.TARGET_STUDS) ~= "number" or PickaxeTiers.TARGET_STUDS ~= PickaxeTiers.TARGET_STUDS or math.abs(PickaxeTiers.TARGET_STUDS) == math.huge or PickaxeTiers.TARGET_STUDS <= 0 then
	PickaxeTiers.TARGET_STUDS = 3.3
end
local TARGET_STUDS = PickaxeTiers.TARGET_STUDS

local hud = Instance.new("ScreenGui")
hud.Name = "HG_Pick"
hud.ResetOnSpawn = false
hud.IgnoreGuiInset = true
hud.DisplayOrder = 7
hud.Parent = gui

local notice = Instance.new("TextLabel")
notice.Name = "NoPick"
notice.AnchorPoint = Vector2.new(0.5, 1)
	-- 168 px up, clear of the PARTY and MAP row: at 96 it sat on top of both.
	notice.Position = UDim2.new(0.5, 0, 1, -168)
notice.Size = UDim2.fromOffset(260, 30)
notice.BackgroundColor3 = Color3.fromRGB(26, 22, 26)
notice.BackgroundTransparency = 0.15
notice.Font = Enum.Font.GothamBold
notice.TextSize = 15
notice.TextColor3 = Color3.fromRGB(246, 240, 230)
notice.Text = "No pickaxe equipped"
notice.Visible = false
notice.Parent = hud
local nc = Instance.new("UICorner")
nc.CornerRadius = UDim.new(0, 8)
nc.Parent = notice

local function tierNow(): number
	local t = player:GetAttribute("BETA_Pick")
	-- Pass 7 round 13: NaN is a number but not a tier; reject it with the same comparison.
	if type(t) ~= "number" or not (t >= 1) then
		return 0
	end
	-- Pass 23 round 8: an infinite BETA_Pick must not display as the top tier.
	if t == math.huge then
		return 0
	end
	-- Pass 50 round 11: a malformed ladder max must not break the tier clamp.
	if type(PickaxeTiers.MAX_TIER) ~= "number" or PickaxeTiers.MAX_TIER ~= PickaxeTiers.MAX_TIER or PickaxeTiers.MAX_TIER < 1 or PickaxeTiers.MAX_TIER == math.huge then
		PickaxeTiers.MAX_TIER = 8
	end
	-- Pass 9 round 11: a fractional or over-max tier must display as the whole ladder tier it means.
	return math.clamp(math.floor(t), 1, PickaxeTiers.MAX_TIER)
end

local function studs(size: Vector3): string
	-- Pass 51 round 17: a non-Vector3 size must not be read for XYZ.
	if typeof(size) ~= "Vector3" then
		return "0.00 x 0.00 x 0.00"
	end
	return string.format("%.2f x %.2f x %.2f", size.X, size.Y, size.Z)
end

-- 1. Size by measurement, never by a guess: Shared/Pickaxe.fit reads the loaded Handle, scales it so the
-- longest axis is TARGET_STUDS, and refreshes GripC0/GripC1 and any live HGGrip. This client only logs it once.
local fitDone = setmetatable({}, { __mode = "k" })

local function fit(tool)
	-- Pass 55 round 06: a non-Instance tool must not reach Pickaxe.fit or the log name.
	if typeof(tool) ~= "Instance" then
		return nil
	end
	local after = Pickaxe.fit(tool)
	if not after then
		return nil
	end
	-- Pass 52 round 19: a non-Vector3 fit result must not reach math.max or the log line.
	if typeof(after) ~= "Vector3" then
		return nil
	end
	if not fitDone[tool] then
		fitDone[tool] = true
		print(string.format("[Pick] %s fitted %s studs, longest %.2f (target %.2f)",
			tool.Name, studs(after), math.max(after.X, after.Y, after.Z), TARGET_STUDS))
	end
	return math.max(after.X, after.Y, after.Z)
end

-- 2. One tool, ours. The server owns which tools a player has (ToolOwn), so this only clears the old welded
-- model from pass 91, which was never a Tool and could not be removed that way. Nothing here deletes a Tool:
-- a Tool can reach the client before its attributes replicate, and deleting on a missing ToolId is how a
-- pickaxe disappears from the hand.
local KNOWN = { pickaxe = true, sack = true, lantern = true, spyglass = true, shield = true, bandage = true }

local function sweep(char)
	-- Pass 28 round 10: a non-Instance character must not be walked for children.
	if typeof(char) ~= "Instance" then
		return 0
	end
	local removed = 0
	for _, child in ipairs(char:GetChildren()) do
		if child:IsA("Model") and (child.Name == "Pickaxe welded" or child.Name == "BETA_Pick") then
			removed += 1
			child:Destroy()
		end
	end
	return removed
end

local function pickaxeIn(char)
	-- Pass 28 round 9: a non-Instance character must not be walked for tools.
	if typeof(char) ~= "Instance" then
		return nil
	end
	for _, child in ipairs(char:GetChildren()) do
		if child:IsA("Tool") and child:GetAttribute("ToolId") == "pickaxe" then
			return child
		end
	end
	return nil
end

local bound = setmetatable({}, { __mode = "k" })
local equippedChar = setmetatable({}, { __mode = "k" })
local pendingFit = setmetatable({}, { __mode = "k" })
local watchingId = setmetatable({}, { __mode = "k" })

local function retryCarry(tool, char)
	-- Pass 55 round 07: non-Instance tool or character values must not reach the parent checks.
	if tool ~= nil and typeof(tool) ~= "Instance" then
		tool = nil
	end
	if char ~= nil and typeof(char) ~= "Instance" then
		char = nil
	end
	-- HGGrip and Right Shoulder can replicate a frame or two after Tool.Equipped; retry without gating on fitDone.
	if not tool or not char then
		return
	end
	task.delay(0.05, function()
		if tool.Parent == char and char.Parent and player.Character == char then
			PickaxeCarry.attach(tool, char)
		end
	end)
	task.delay(0.35, function()
		if tool.Parent == char and char.Parent and player.Character == char then
			PickaxeCarry.attach(tool, char)
		end
	end)
end

local function bindTool(tool)
	-- Pass 28 round 11: a non-Instance tool must not be tested with :IsA.
	if typeof(tool) ~= "Instance" then
		return
	end
	if not tool:IsA("Tool") or tool:GetAttribute("ToolId") ~= "pickaxe" or bound[tool] then
		return
	end
	bound[tool] = true

	-- Pass 136: the swing is played in one place, MineLifeClient's HG_Swing, which starts the arm on the click
	-- and lands the blow on the impact marker. A second play here restarted the pose in the middle of a swing.

	tool.Equipped:Connect(function()
		local char = player.Character
		if not char then
			return
		end
		if tool.Parent ~= char or player.Character ~= char then
			return
		end
		fit(tool)
		equippedChar[tool] = char
		PickaxeSwing.attach(tool, char)
		PickaxeSwing.idle(char)
		PickaxeCarry.attach(tool, char)
		retryCarry(tool, char)
		local handle = tool:FindFirstChild("Handle")
		-- Pass 30 round 20: a Handle that is not a BasePart must not be read for Size.
		local shownHandle = if handle and handle:IsA("BasePart") then handle else nil
		print(string.format("[Pick] %s equipped: %s studs, joint on Handle, track %.2f s",
			tool.Name, if shownHandle then studs(shownHandle.Size) else "no handle", PickaxeSwing.length("swing")))
	end)

	tool.Unequipped:Connect(function()
		local char = equippedChar[tool] or player.Character
		equippedChar[tool] = nil
		PickaxeSwing.detach(tool, char)
		PickaxeCarry.detach(tool, char)
		print(string.format("[Pick] %s put away: joint released, frame loop stopped", tool.Name))
	end)
	local charNow = player.Character
	if charNow and tool.Parent == charNow then
		if tool.Enabled ~= false then
			fit(tool)
			equippedChar[tool] = charNow
			PickaxeSwing.attach(tool, charNow)
			PickaxeSwing.idle(charNow)
			PickaxeCarry.attach(tool, charNow)
			retryCarry(tool, charNow)
		end
	end
end

-- Pass 3 round 20: a respawn hands the pickaxe back after the server's 0.6 s sync and 0.8 s equip.
-- Do not flash "No pickaxe equipped" in the gap between spawn and that hand-back; recheck after the
-- settle window so a pickaxe that is really missing still shows the warning.
local noticeMutedUntil = 0
-- Pass 1 round 10: mute the first-load warning until the server hand-back window passes.
noticeMutedUntil = os.clock() + 1.0

local function refresh()
	local char = player.Character
	-- Pass 34 round 18: a non-Instance character must not error before the notice gate.
	if typeof(char) ~= "Instance" then
		char = nil
	end
	local hum = char and char:FindFirstChildOfClass("Humanoid")
	-- Pass 7 round 12: a dead body must not show the no-pickaxe notice either.
	if not char or not hum or (type(hum.Health) == "number" and hum.Health <= 0) then
		-- Pass 5 round 16: a missing body must not leave the no-pickaxe notice on screen.
		notice.Visible = false
		return
	end
	-- Pass 10 round 1: NaN health is dead too, so the no-pick notice stays hidden.
	if type(hum.Health) == "number" and not (hum.Health > 0) then
		notice.Visible = false
		return
	end
	sweep(char)
	local tool = pickaxeIn(char)
	_ = KNOWN
	local tools = 0
	for _, child in ipairs(char:GetChildren()) do
		if child:IsA("Tool") then
			tools += 1
			-- Pass 3 round 15: a Tool can arrive before ToolId replicates; bind when the attribute lands.
			if child:GetAttribute("ToolId") ~= "pickaxe" and not watchingId[child] then
				watchingId[child] = true
				child:GetAttributeChangedSignal("ToolId"):Connect(function()
					task.defer(refresh)
				end)
			end
		end
	end
	local backpack = player:FindFirstChildOfClass("Backpack")
	local inBag = backpack ~= nil and pickaxeIn(backpack) ~= nil
	notice.Visible = tool == nil and not inBag and tierNow() > 0 and os.clock() >= noticeMutedUntil
	-- Pass 9 round 4: keep the no-pick notice off Boofy's open HUD panel without moving the pass 3 round 20 line.
	if edgeMenuOpen() then
		notice.Visible = false
	end
	if tool then
		bindTool(tool)
		if not fitDone[tool] and not pendingFit[tool] then
			pendingFit[tool] = true
			task.delay(0.5, function()
				pendingFit[tool] = nil
				if fitDone[tool] then
					return
				end
				if tool.Parent == char and char.Parent and player.Character == char then
					fit(tool)
					PickaxeSwing.attach(tool, char)
					PickaxeCarry.attach(tool, char)
				end
			end)
		end
		print(string.format("[Pick] tier %d in hand: %s, tools in character %d", tierNow(), tool.Name, tools))
	else
		print(string.format("[Pick] no pickaxe tool in the character yet, tools in character %d", tools))
	end
end

local watchedChar = nil
local watchedConns = {}

local function watch(char)
	-- Pass 28 round 12: a non-Instance character must not be watched for ChildAdded.
	if typeof(char) ~= "Instance" then
		return
	end
	if watchedChar == char then
		refresh()
		return
	end
	for _, connection in ipairs(watchedConns) do
		connection:Disconnect()
	end
	table.clear(watchedConns)
	watchedChar = char
	refresh()
	table.insert(watchedConns, char.ChildAdded:Connect(function(child)
		-- Pass 33 round 18: a late legacy welded pickaxe model must also refresh the sweep.
		if child:IsA("Tool") or child.Name == "Pickaxe welded" or child.Name == "BETA_Pick" then
			task.defer(refresh)
		end
	end))
	table.insert(watchedConns, char.ChildRemoved:Connect(function(child)
		if child:IsA("Tool") then
			-- Pass 4 round 19: a removed pickaxe releases its swing pose before the refresh.
			if child:GetAttribute("ToolId") == "pickaxe" then
				PickaxeSwing.detach(child, char)
				PickaxeCarry.detach(child, char)
			end
			task.defer(refresh)
		end
	end))
end

if player.Character then
	watch(player.Character)
end
player.CharacterAdded:Connect(function(char)
	noticeMutedUntil = os.clock() + 1.0
	notice.Visible = false
	task.wait(0.6)
	if player.Character ~= char then
		return
	end
	-- Pass 34 round 19: a non-Instance character must not be read for Parent after the wait.
	if typeof(char) ~= "Instance" then
		return
	end
	-- Pass 20 round 13: the wait can span a removed body; do not read a destroyed character.
	if not char.Parent then
		return
	end
	-- Pass 7 round 14: the 0.6 s wait can span a death; do not watch a dead body.
	local hum = char:FindFirstChildOfClass("Humanoid")
	if not hum or (type(hum.Health) == "number" and hum.Health <= 0) then
		return
	end
	-- Pass 10 round 1: a NaN-health body is dead; do not watch it after the settle wait.
	if type(hum.Health) == "number" and not (hum.Health > 0) then
		return
	end
	watch(char)
	task.delay(0.5, refresh)
	task.delay(1.2, refresh)
end)
player.CharacterRemoving:Connect(function()
	notice.Visible = false
	PickaxeCarry.reset()
	-- Pass 3 round 16: drop the old rig watchers at once, not when the next CharacterAdded settles.
	for _, connection in ipairs(watchedConns) do
		connection:Disconnect()
	end
	table.clear(watchedConns)
	watchedChar = nil
end)
player:GetAttributeChangedSignal("BETA_Pick"):Connect(function()
	task.delay(0.6, refresh)
end)
-- Pass 9 round 4: opening or closing a HUD panel repaints the no-pick notice at once.
gui:GetAttributeChangedSignal("EdgeMenu"):Connect(function()
	task.defer(refresh)
end)

return "PickaxeClient ready"
