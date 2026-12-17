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
local PickaxeCarry
if script and script.Parent then
	PickaxeCarry = require(script.Parent:WaitForChild("PickaxeCarry"))
else
	PickaxeCarry = { attach = function() end, detach = function() end, reset = function() end }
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
	-- Pass 17 round 3: an infinite BETA_Pick is not a tier; read it as no tier.
	if t == math.huge or t == -math.huge then
		return 0
	end
	-- Pass 9 round 11: a fractional or over-max tier must display as the whole ladder tier it means.
	return math.clamp(math.floor(t), 1, PickaxeTiers.MAX_TIER)
end

local function studs(size: Vector3): string
	return string.format("%.2f x %.2f x %.2f", size.X, size.Y, size.Z)
end

-- 1. Size by measurement, never by a guess: Shared/Pickaxe.fit reads the loaded Handle, scales it so the
-- longest axis is TARGET_STUDS, and refreshes GripC0/GripC1 and any live HGGrip. This client only logs it once.
local fitDone = setmetatable({}, { __mode = "k" })

local function fit(tool)
	local after = Pickaxe.fit(tool)
	if not after then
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
	for _, child in ipairs(char:GetChildren()) do
		if child:IsA("Tool") and child:GetAttribute("ToolId") == "pickaxe" then
			-- Pass 13 round 10: a pickaxe without a Handle BasePart is not a usable pickaxe in hand.
			local handle = child:FindFirstChild("Handle")
			if handle and handle:IsA("BasePart") then
				-- Pass 16 round 14: a disabled or hidden pickaxe is not usable in hand.
				if child.Enabled ~= false and (handle.Transparency or 0) < 1 and (handle.LocalTransparencyModifier or 0) < 1 then
					return child
				end
			end
		end
	end
	return nil
end

local bound = setmetatable({}, { __mode = "k" })
local equippedChar = setmetatable({}, { __mode = "k" })
local pendingFit = setmetatable({}, { __mode = "k" })
local watchingId = setmetatable({}, { __mode = "k" })
-- Pass 14 round 4: track the ToolId watcher so a rebind replaces it instead of adding another.
local idConns = setmetatable({}, { __mode = "k" })
-- Pass 16 round 12: keep one Equipped and one Unequipped hook when a Tool returns to the pickaxe ToolId.
local eqConns = setmetatable({}, { __mode = "k" })
local unConns = setmetatable({}, { __mode = "k" })

-- Pass 15 round 19: bindTool is declared before refresh, so its ToolId watcher calls through this forward hook.
local refreshHook = nil

local function bindTool(tool)
	if not tool:IsA("Tool") or tool:GetAttribute("ToolId") ~= "pickaxe" or bound[tool] then
		return
	end
	bound[tool] = true
	-- Pass 14 round 4: drop an older ToolId watcher before a rebound tool gets a fresh one.
	if idConns[tool] then
		idConns[tool]:Disconnect()
		idConns[tool] = nil
	end
	-- Pass 13 round 13: if this Tool is reused with another ToolId, release swing and carry and allow a later bind.
	idConns[tool] = tool:GetAttributeChangedSignal("ToolId"):Connect(function()
		if tool:GetAttribute("ToolId") ~= "pickaxe" then
			local char = equippedChar[tool] or player.Character
			equippedChar[tool] = nil
			PickaxeSwing.detach(tool, char)
			PickaxeCarry.detach(tool, char)
			bound[tool] = nil
		end
		-- Pass 15 round 19: repaint the notice and rebind state on any ToolId change.
		if refreshHook then
			task.defer(refreshHook)
		end
	end)

	-- Pass 136: the swing is played in one place, MineLifeClient's HG_Swing, which starts the arm on the click
	-- and lands the blow on the impact marker. A second play here restarted the pose in the middle of a swing.

	-- Pass 16 round 12: a ToolId round trip rebinds the Tool; replace its old equip hooks instead of stacking them.
	if eqConns[tool] then
		eqConns[tool]:Disconnect()
		eqConns[tool] = nil
	end
	if unConns[tool] then
		unConns[tool]:Disconnect()
		unConns[tool] = nil
	end
	eqConns[tool] = tool.Equipped:Connect(function()
		-- Pass 16 round 20: a repurposed Tool is not the pickaxe and cannot use the pickaxe equip hook.
		if tool:GetAttribute("ToolId") ~= "pickaxe" then
			return
		end
		-- Pass 17 round 4: a disabled or locked pickaxe cannot bind the equipped grip and carry.
		if tool.Enabled == false then
			return
		end
		local char = player.Character
		if not char then
			return
		end
		if tool.Parent ~= char or player.Character ~= char then
			return
		end
		-- Pass 16 round 13: a hidden Handle cannot bind the equipped pickaxe.
		local handleEq = tool:FindFirstChild("Handle")
		if not handleEq or not handleEq:IsA("BasePart") or (handleEq.Transparency or 0) >= 1 or (handleEq.LocalTransparencyModifier or 0) >= 1 then
			return
		end
		-- Pass 18 round 2: a non-number or NaN Transparency is not a visible Handle either.
		if type(handleEq.Transparency) ~= "number" or handleEq.Transparency ~= handleEq.Transparency or type(handleEq.LocalTransparencyModifier) ~= "number" or handleEq.LocalTransparencyModifier ~= handleEq.LocalTransparencyModifier then
			return
		end
		fit(tool)
		equippedChar[tool] = char
		PickaxeSwing.attach(tool, char)
		PickaxeSwing.idle(char)
		PickaxeCarry.attach(tool, char)
		local handle = tool:FindFirstChild("Handle")
		print(string.format("[Pick] %s equipped: %s studs, joint on Handle, track %.2f s",
			tool.Name, if handle then studs(handle.Size) else "no handle", PickaxeSwing.length("swing")))
	end)

	unConns[tool] = tool.Unequipped:Connect(function()
		-- Pass 16 round 20: a repurposed Tool is not the pickaxe and cannot use the pickaxe unequip hook.
		if tool:GetAttribute("ToolId") ~= "pickaxe" then
			return
		end
		local char = equippedChar[tool] or player.Character
		equippedChar[tool] = nil
		PickaxeSwing.detach(tool, char)
		PickaxeCarry.detach(tool, char)
		print(string.format("[Pick] %s put away: joint released, frame loop stopped", tool.Name))
	end)
	-- Pass 15 round 18: an already equipped pickaxe must bind swing grip and carry when bindTool first sees it.
	local charNow = player.Character
	if charNow and tool.Parent == charNow and tool.Enabled ~= false then
		-- Pass 16 round 13: a hidden Handle cannot bind the already equipped pickaxe.
		local handleNow = tool:FindFirstChild("Handle")
		if handleNow and handleNow:IsA("BasePart") and (handleNow.Transparency or 0) < 1 and (handleNow.LocalTransparencyModifier or 0) < 1 then
		fit(tool)
		equippedChar[tool] = charNow
		PickaxeSwing.attach(tool, charNow)
		PickaxeSwing.idle(charNow)
		PickaxeCarry.attach(tool, charNow)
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
	-- Pass 14 round 5: a non-number or infinite Health is not a living body; hide the notice.
	if type(hum.Health) ~= "number" or hum.Health == math.huge or hum.Health == -math.huge then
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
				-- Pass 15 round 20: the delayed fit must not scale or attach a Tool whose ToolId changed, disabled or lost its visible Handle.
				local toolId = tool:GetAttribute("ToolId")
				local handle = tool:FindFirstChild("Handle")
				if toolId ~= "pickaxe" or tool.Enabled == false or not handle or not handle:IsA("BasePart") then
					return
				end
				if (handle.Transparency or 0) >= 1 or (handle.LocalTransparencyModifier or 0) >= 1 then
					return
				end
				-- Pass 18 round 2: a non-number or NaN Transparency is not a visible Handle either.
				if type(handle.Transparency) ~= "number" or handle.Transparency ~= handle.Transparency or type(handle.LocalTransparencyModifier) ~= "number" or handle.LocalTransparencyModifier ~= handle.LocalTransparencyModifier then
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

-- Pass 15 round 19: let bindTool's ToolId watcher request a fresh notice and bind.
refreshHook = refresh

local watchedChar = nil
local watchedConns = {}

local function watch(char)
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
		if child:IsA("Tool") then
			task.defer(refresh)
		end
	end))
	table.insert(watchedConns, char.ChildRemoved:Connect(function(child)
		if child:IsA("Tool") then
			-- Pass 4 round 19: a removed pickaxe releases its swing pose before the refresh.
			if child:GetAttribute("ToolId") == "pickaxe" then
				-- Pass 13 round 17: drop the old character link when the pickaxe leaves the body.
				equippedChar[child] = nil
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
	-- Pass 7 round 14: the 0.6 s wait can span a death; do not watch a dead body.
	local hum = char:FindFirstChildOfClass("Humanoid")
	if not hum or (type(hum.Health) == "number" and hum.Health <= 0) then
		return
	end
	-- Pass 10 round 1: a NaN-health body is dead; do not watch it after the settle wait.
	if type(hum.Health) == "number" and not (hum.Health > 0) then
		return
	end
	-- Pass 14 round 5: a non-number or infinite Health body must not be watched after the settle wait.
	if type(hum.Health) ~= "number" or hum.Health == math.huge or hum.Health == -math.huge then
		return
	end
	watch(char)
	task.delay(0.5, refresh)
	task.delay(1.2, refresh)
end)
player.CharacterRemoving:Connect(function()
	PickaxeCarry.reset()
	notice.Visible = false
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
