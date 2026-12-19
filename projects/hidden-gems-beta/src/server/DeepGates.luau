--!nonstrict
-- ServerScriptService/BetaServer/DeepGates
-- Walk-around pass 3: the Ring Gate of the Deep had two enabled prompts with no handler.
-- DescendPrompt on HG_Descent_Gates.PortalVeil_Top moves the player to the ArrivalPad gate in the
-- Gloaming Reach; AscendPrompt on HG_Gloaming_Reach.PortalVeil_Deep moves the player back to the
-- street in front of the top gate. Same-place moves only, so nothing is saved or published.
local Players = game:GetService("Players")

local DeepGates = {}
local COOLDOWN = 3
local GATE_ATTR = "HG_DeepGateAt"
local TOWN_NAME = "HG_Town_G0"
-- Gloaming Reach sits at y -990; the place default FallenPartsDestroyHeight (-500) destroys the
-- player's body parts on arrival. Keep the destroy line under the whole deep area.
local FALL_FLOOR = -2000

-- Descend: surface street (floor y 0) -> Gloaming Reach ArrivalPad (top y -990.2), facing the deep gate.
-- Ascend: deep pad -> street in front of the top gate, facing the gate.
local ROUTES = {
	DescendPrompt = {
		to = CFrame.lookAt(Vector3.new(3995, -987.0, -16), Vector3.new(3995, -987.0, -6)),
		toast = "You pass through the Ring Gate and descend to the Gloaming Reach.",
	},
	AscendPrompt = {
		to = CFrame.lookAt(Vector3.new(4130, 3.4, 760), Vector3.new(4140, 3.4, 760)),
		toast = "You pass through the Ring Gate and climb back to the surface.",
	},
}

local started = false
local last = {}

-- 2026-12-19: the descent gate needs player level 5 (Config.economy.gatePass.level). Ascend stays free.
local function gateBlocked(player: Player, promptName: string): (boolean, string?)
	if promptName ~= "DescendPrompt" then
		return false, nil
	end
	local okC, ConfigMod = pcall(function()
		return require(game:GetService("ReplicatedStorage"):WaitForChild("Shared"):WaitForChild("Config"))
	end)
	local need = 5
	if okC and type(ConfigMod) == "table" and type(ConfigMod.economy) == "table" and type(ConfigMod.economy.gatePass) == "table" then
		local raw = ConfigMod.economy.gatePass.level
		if type(raw) == "number" and raw == raw and raw >= 1 and raw < math.huge then
			need = math.floor(raw)
		end
	end
	local okL, Levels = pcall(function()
		return require(game:GetService("ReplicatedStorage"):WaitForChild("Shared"):WaitForChild("Levels"))
	end)
	local okS, SaveMod = pcall(function()
		return require(script.Parent:WaitForChild("Save", 5))
	end)
	local exp = 0
	if okS and type(SaveMod) == "table" and type(SaveMod.profile) == "function" then
		local okP, profile = pcall(SaveMod.profile, player)
		if okP and type(profile) == "table" then
			if type(profile.exp) == "number" and profile.exp == profile.exp then
				exp = profile.exp
			elseif type(profile.wallet) == "table" and type(profile.wallet.exp) == "number" then
				exp = profile.wallet.exp
			end
		end
	end
	local level = 1
	if okL and type(Levels) == "table" and type(Levels.fromExp) == "function" then
		local okV, lv = pcall(Levels.fromExp, exp)
		if okV and type(lv) == "number" then
			level = lv
		end
	end
	if level < need then
		return true, string.format("Descend gate needs level %d (you are level %d)", need, level)
	end
	return false, nil
end

local function saveToast(player: Player, text: string)
	if typeof(player) ~= "Instance" or type(text) ~= "string" then
		return
	end
	if not player:IsA("Player") then
		return
	end
	local ok, Save = pcall(function()
		return require(script.Parent:WaitForChild("Save", 5))
	end)
	if ok and type(Save) == "table" and type(Save.toast) == "function" then
		Save.toast(player, text)
		return
	end
	player:SetAttribute("BETA_Toast", text)
	player:SetAttribute("BETA_ToastAt", os.clock())
end

local function refreshZone()
	local ok, ZoneLight = pcall(function()
		return require(script.Parent:WaitForChild("ZoneLight", 5))
	end)
	if ok and type(ZoneLight) == "table" and type(ZoneLight.refresh) == "function" then
		pcall(ZoneLight.refresh)
	end
end

local function travel(player: Player, promptName: string)
	if typeof(player) ~= "Instance" or not player:IsA("Player") then
		return
	end
	if type(promptName) ~= "string" then
		return
	end
	local route = ROUTES[promptName]
	if not route then
		return
	end
	local character = player.Character
	if character ~= nil and typeof(character) ~= "Instance" then
		return
	end
	local root = character and character:FindFirstChild("HumanoidRootPart")
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	if not root or not root:IsA("BasePart") or not humanoid or humanoid.Health <= 0 then
		return
	end
	-- Streaming is on: ask for the destination area first so the deep pad is there before the move.
	if type(player.RequestStreamAroundAsync) == "function" then
		pcall(function()
			player:RequestStreamAroundAsync(route.to.Position, 4)
		end)
	end
	-- FallSave forgets the old ground only when this attribute is fresh; set it in the same
	-- synchronous frame as the move so the deep drop is a door, not a fall.
	local stamp = os.clock()
	player:SetAttribute(GATE_ATTR, stamp)
	root.AssemblyLinearVelocity = Vector3.zero
	root.AssemblyAngularVelocity = Vector3.zero
	root.CFrame = route.to
	-- Clear the marker after FallSave sees it once, so it logs one gate line and not one per frame.
	task.delay(0.25, function()
		if player.Parent and player:GetAttribute(GATE_ATTR) == stamp then
			player:SetAttribute(GATE_ATTR, nil)
		end
	end)
	saveToast(player, route.toast)
	refreshZone()
end

function DeepGates.start()
	if started then
		return "DeepGates already started"
	end
	started = true
	local town = workspace:FindFirstChild(TOWN_NAME)
	if not town then
		print("[DeepGates] no " .. TOWN_NAME .. " here (map place); ring gates skipped")
		return "DeepGates skipped"
	end
	local floorNow = workspace.FallenPartsDestroyHeight
	if type(floorNow) ~= "number" or floorNow ~= floorNow or floorNow > FALL_FLOOR then
		workspace.FallenPartsDestroyHeight = FALL_FLOOR
		print(string.format("[DeepGates] FallenPartsDestroyHeight %s -> %d for the deep area", tostring(floorNow), FALL_FLOOR))
	end
	local promptNames = { "DescendPrompt", "AscendPrompt" }
	local wired = 0
	for _, promptName in ipairs(promptNames) do
		local prompt = town:FindFirstChild(promptName, true)
		if prompt and prompt:IsA("ProximityPrompt") then
			prompt.Enabled = true
			prompt.RequiresLineOfSight = false
			if type(prompt.MaxActivationDistance) == "number" and prompt.MaxActivationDistance == prompt.MaxActivationDistance and math.abs(prompt.MaxActivationDistance) ~= math.huge and prompt.MaxActivationDistance < 12 then
				prompt.MaxActivationDistance = 14
			end
			prompt.Triggered:Connect(function(player: Player)
				if typeof(player) ~= "Instance" then
					return
				end
				if not player:IsA("Player") then
					return
				end
				local now = os.clock()
				local prev = last[player]
				if prev and now - prev < COOLDOWN then
					return
				end
				last[player] = now
				local blocked, why = gateBlocked(player, promptName)
				if blocked then
					saveToast(player, why or "Descend gate needs level 5")
					return
				end
				travel(player, promptName)
			end)
			wired += 1
			print(string.format("[DeepGates] wired %s at %s", promptName, prompt:GetFullName()))
		else
			-- Pass 52: a missing gate prompt is skipped quietly, never a warning on a normal boot.
			continue
		end
	end
	Players.PlayerRemoving:Connect(function(player)
		last[player] = nil
	end)
	print(string.format("[DeepGates] %d of %d ring gate prompts ready", wired, #promptNames))
	return "DeepGates ready"
end

DeepGates.ROUTES = ROUTES
DeepGates.COOLDOWN = COOLDOWN

return DeepGates
