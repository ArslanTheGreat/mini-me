--!nonstrict
-- ServerScriptService/HG_DeepGate  (Hollow Lanterns only)
-- The Deep Road: stone gates that carry the player between the Level 3 landing and the deep
-- cavern (shaft landing, then Deep Hall). No long tunnel is cut through the rock; the gate is
-- the link. Each gate model in Workspace.HG_DeepGate has Target, ArrivePos and ArriveYaw.

local Players = game:GetService("Players")

local holder = workspace:WaitForChild("HG_DeepGate", 10)
local cooldown = {}

local zoneLight = nil
do
	local ok, mod = pcall(function()
		return require(game:GetService("ServerScriptService").BetaServer:WaitForChild("ZoneLight", 5))
	end)
	if ok then
		zoneLight = mod
	end
end

local function refreshZone()
	if zoneLight and type(zoneLight.refresh) == "function" then
		pcall(zoneLight.refresh)
	end
end

local function hasStringTarget(gate)
	local target = if typeof(gate) == "Instance" and gate:IsA("Model") then gate:GetAttribute("Target") else nil
	return type(target) == "string" and target ~= ""
end

local function gateCount()
	local n = 0
	for _, m in ipairs(holder and holder:GetChildren() or {}) do
		if hasStringTarget(m) then
			n += 1
		end
	end
	return n
end

local function yawOf(gate)
	if typeof(gate) ~= "Instance" then
		return 0
	end
	local raw = gate:GetAttribute("ArriveYaw")
	if type(raw) ~= "number" or raw ~= raw or raw == math.huge or raw == -math.huge then
		return 0
	end
	return raw
end

local function finitePosition(v)
	return typeof(v) == "Vector3" and v.X == v.X and v.Y == v.Y and v.Z == v.Z
		and math.abs(v.X) ~= math.huge and math.abs(v.Y) ~= math.huge and math.abs(v.Z) ~= math.huge
end

local function send(player, gate)
	if typeof(player) ~= "Instance" then
		return
	end
	if typeof(gate) ~= "Instance" then
		return
	end
	local targetName = gate:GetAttribute("Target")
	local target = type(targetName) == "string" and holder and holder:FindFirstChild(targetName)
	if not target then
		return
	end
	local pos = target:GetAttribute("ArrivePos")
	local yaw = yawOf(target)
	if typeof(pos) ~= "Vector3" then
		return
	end
	if not finitePosition(pos) then
		return
	end
	local character = player.Character
	if typeof(character) ~= "Instance" then
		return
	end
	local root = character:FindFirstChild("HumanoidRootPart")
	local humanoid = character:FindFirstChildOfClass("Humanoid")
	if not (root and root:IsA("BasePart") and humanoid and humanoid.Health > 0) then
		return
	end
	local now = os.clock()
	local last = cooldown[player]
	if last and now - last < 1.5 then
		return
	end
	cooldown[player] = now
	-- FallSave sees this and forgets the old ground, so the gate drop is not treated as a fall.
	player:SetAttribute("HG_DeepGateAt", now)
	if type(player.RequestStreamAroundAsync) == "function" then
		pcall(function()
			player:RequestStreamAroundAsync(pos, 4)
		end)
	end
	root.AssemblyLinearVelocity = Vector3.zero
	root.AssemblyAngularVelocity = Vector3.zero
	root.CFrame = CFrame.new(pos) * CFrame.Angles(0, math.rad(yaw), 0)
	refreshZone()
	print(string.format("[HG_DeepGate] %s %s -> %s at %.1f, %.1f, %.1f",
		player.Name, gate.Name, target.Name, pos.X, pos.Y, pos.Z))
end

if holder then
	local wired = 0
	for _, gate in ipairs(holder:GetChildren()) do
		if hasStringTarget(gate) then
			local prompt = gate:FindFirstChild("DeepPrompt", true)
			if prompt and prompt:IsA("ProximityPrompt") then
				prompt.Triggered:Connect(function(player)
					send(player, gate)
				end)
				wired += 1
			else
				warn("[HG_DeepGate] gate " .. gate.Name .. " has no DeepPrompt")
			end
		end
	end
	print(string.format("[HG_DeepGate] ready: %d gates wired of %d", wired, gateCount()))
else
	warn("[HG_DeepGate] no HG_DeepGate holder found")
end

Players.PlayerRemoving:Connect(function(player)
	cooldown[player] = nil
end)

