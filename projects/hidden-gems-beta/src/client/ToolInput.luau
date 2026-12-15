--!nonstrict
-- StarterPlayerScripts/BetaClient/ToolInput
-- Pass 111: one input path for every tool except the pickaxe. The pickaxe keeps its own `HG_Swing` binding in
-- MineLifeClient, so this file never binds the pickaxe and never binds a second time.
--
-- Owner's rule, given twice: no SWING button, no SPRINT button, no BOARD button. The same applies to every
-- tool here. `BindAction(..., false, ...)` is the important argument: false means no touch button is created.
-- A tap anywhere in the world uses the tool in the hand.
--
-- The server owns the truth: it checks the cooldown and sets `LanternOn`, `SpyglassOn` and `Blocking` on the
-- player. This file only makes those three read on screen, and never trusts a local timer for the hit.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local ContextActionService = game:GetService("ContextActionService")
local RunService = game:GetService("RunService")

local player = Players.LocalPlayer

-- the five tools this file drives, in the order the HUD checker expects
local TOOLS = { "sack", "lantern", "spyglass", "shield", "bandage" }

local function isToolId(id: string): boolean
	for _, name in ipairs(TOOLS) do
		if name == id then
			return true
		end
	end
	return false
end

-- the tool in her hand that this file owns, never the pickaxe
local function equippedTool(): Tool?
	local char = player.Character
	if not char then
		return nil
	end
	for _, child in ipairs(char:GetChildren()) do
		if child:IsA("Tool") then
			local id = child:GetAttribute("ToolId")
			if type(id) == "string" and isToolId(id) then
				return child
			end
		end
	end
	return nil
end

local function cooldownOf(tool: Tool): number
	local cd = tool:GetAttribute("Cooldown")
	if type(cd) ~= "number" or cd <= 0 then
		return 0.4
	end
	return cd
end

local lastUse: { [string]: number } = {}

local function ready(id: string, tool: Tool): boolean
	local now = os.clock()
	local last = lastUse[id] or -100
	if now - last < cooldownOf(tool) then
		return false
	end
	lastUse[id] = now
	return true
end

-- one place that decides what a use means on this client, so the binding and Tool.Activated cannot drift
local function useTool(source: string)
	local tool = equippedTool()
	if not tool then
		return
	end
	local id = tool:GetAttribute("ToolId")
	if type(id) ~= "string" then
		return
	end
	if not ready(id, tool) then
		return
	end
	-- the server opens HG_ToolUse in ReplicatedStorage; a folder of the same name is accepted too
	local use = ReplicatedStorage:FindFirstChild("HG_ToolUse")
	if not use then
		local folder = ReplicatedStorage:FindFirstChild("HG_ToolRemotes")
		use = folder and folder:FindFirstChild("HG_ToolUse")
	end
	if use and use:IsA("RemoteEvent") then
		use:FireServer(id)
	end
	if id == "sack" or id == "bandage" then
		-- these two change server state only; one line so the log shows the tap reached us
		print(string.format("[Tool] %s used from %s", id, source))
	else
		print(string.format("[Tool] %s used from %s", id, source))
	end
end

local function onAction(_name: string, state: Enum.UserInputState)
	if state == Enum.UserInputState.Begin then
		useTool("binding")
	end
	return Enum.ContextActionResult.Pass
end

-- false: no touch button. This is the owner's rule, and it is the only safe value here.
-- Pass 168: Q stays free for party/card rotation and the world TakePrompt; right click and ButtonY only.
ContextActionService:BindAction("HG_Use", onAction, false,
	Enum.UserInputType.MouseButton2, Enum.KeyCode.ButtonY)

-- the desktop second trigger, hooked once per tool so a re-equip does not stack connections
local hooked: { [Tool]: boolean } = {}

local function hookTool(tool: Instance)
	if not tool:IsA("Tool") or hooked[tool] then
		return
	end
	local id = tool:GetAttribute("ToolId")
	if type(id) ~= "string" or not isToolId(id) then
		return
	end
	hooked[tool] = true
	tool.Activated:Connect(function()
		useTool("activated")
	end)
end

local function scan()
	local char = player.Character
	if not char then
		return
	end
	for _, child in ipairs(char:GetChildren()) do
		hookTool(child)
	end
end

player.CharacterAdded:Connect(function()
	task.wait(0.5)
	scan()
end)
scan()

-- ---------------------------------------------------------------- what the server says, shown on the client
local function handleOf(tool: Tool): BasePart?
	local h = tool:FindFirstChild("Handle")
	if h and h:IsA("BasePart") then
		return h
	end
	return nil
end

local lanternLight: PointLight? = nil
local spyglassBase: number? = nil

local function showLantern(onNow: boolean)
	local tool = equippedTool()
	local handle = tool and handleOf(tool)
	if not handle then
		if lanternLight then
			lanternLight.Enabled = false
		end
		return
	end
	if not lanternLight or lanternLight.Parent ~= handle then
		if lanternLight then
			lanternLight:Destroy()
		end
		local light = Instance.new("PointLight")
		light.Name = "HG_LanternLight"
		light.Color = Color3.fromRGB(255, 214, 150)
		light.Brightness = 0
		light.Range = 22
		light.Shadows = false
		light.Parent = handle
		lanternLight = light
	end
	local light = lanternLight
	if not light then
		return
	end
	light.Enabled = onNow
	light.Brightness = if onNow then 1.4 else 0
end

local function showSpyglass(onNow: boolean)
	local camera = workspace.CurrentCamera
	if not camera then
		return
	end
	if onNow then
		if not spyglassBase then
			spyglassBase = camera.FieldOfView
		end
		camera.FieldOfView = 24
	else
		if spyglassBase then
			camera.FieldOfView = spyglassBase
			spyglassBase = nil
		end
	end
end

local function showShield(blocking: boolean)
	local tool = equippedTool()
	local handle = tool and handleOf(tool)
	if not handle then
		return
	end
	local base = tool:GetAttribute("BaseColour")
	if typeof(base) == "Color3" then
		handle.Color = if blocking then Color3.fromRGB(206, 214, 226) else base
	end
end

player:GetAttributeChangedSignal("LanternOn"):Connect(function()
	showLantern(player:GetAttribute("LanternOn") == true)
end)
player:GetAttributeChangedSignal("SpyglassOn"):Connect(function()
	showSpyglass(player:GetAttribute("SpyglassOn") == true)
end)
player:GetAttributeChangedSignal("Blocking"):Connect(function()
	showShield(player:GetAttribute("Blocking") == true)
end)

-- if she puts the tool away or swaps it, the three views must follow at once
RunService.Heartbeat:Connect(function()
	local tool = equippedTool()
	if not tool then
		if lanternLight and lanternLight.Enabled then
			showLantern(false)
		end
		return
	end
	local id = tool:GetAttribute("ToolId")
	if id == "lantern" then
		showLantern(player:GetAttribute("LanternOn") == true)
	elseif id == "spyglass" then
		showSpyglass(player:GetAttribute("SpyglassOn") == true)
	elseif id == "shield" then
		showShield(player:GetAttribute("Blocking") == true)
	end
end)

print("[Tool] input ready: HG_Use bound to right click and ButtonY, no on-screen button, pickaxe left to HG_Swing")
return "ToolInput ready"
