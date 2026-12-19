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
--
-- Pass 169: the three views are event driven. There is no Heartbeat: the character and tool children, the
-- ToolId/BaseColour tool attributes and the three player attributes call sync(), and each property is only
-- written when its value changes.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local ContextActionService = game:GetService("ContextActionService")

local player = Players.LocalPlayer

-- the five tools this file drives, in the order the HUD checker expects
local TOOLS = { "sack", "lantern", "spyglass", "shield", "bandage" }

local function isToolId(id: string): boolean
	-- Pass 44 round 11: a non-table TOOLS list must not be walked with ipairs.
	if type(TOOLS) ~= "table" then
		return false
	end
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
	-- Pass 36 round 15: a non-Instance character must not be walked for tools.
	if typeof(char) ~= "Instance" then
		char = nil
	end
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
	-- Pass 41 round 09: a non-Instance tool must not be read for Cooldown.
	if typeof(tool) ~= "Instance" then
		return 0.4
	end
	local cd = tool:GetAttribute("Cooldown")
	if type(cd) ~= "number" or cd ~= cd or cd == math.huge or cd == -math.huge or cd <= 0 then
		return 0.4
	end
	return cd
end

local lastUse: { [string]: number } = {}

local function ready(id: string, tool: Tool): boolean
	-- Pass 41 round 14: a non-string tool id must not be used as a table key.
	if type(id) ~= "string" then
		return false
	end
	local now = os.clock()
	local last = lastUse[id]
	-- Pass 54 round 06: a malformed stored use clock must not break the cooldown compare.
	if type(last) ~= "number" or last ~= last or math.abs(last) == math.huge then
		last = -100
		lastUse[id] = last
	end
	if now - last < cooldownOf(tool) then
		return false
	end
	lastUse[id] = now
	return true
end

-- Pass 8 round 2: useTool refreshes the tool view first, so a camera swap without the CurrentCamera
-- signal catches up on the next tap instead of waiting for a spyglass toggle.
local syncHook: (() -> ())? = nil

-- one place that decides what a use means on this client, so the binding and Tool.Activated cannot drift
local function useTool(source: string)
	if syncHook then
		syncHook()
	end
	local tool = equippedTool()
	if not tool then
		return
	end
	local id = tool:GetAttribute("ToolId")
	if type(id) ~= "string" then
		return
	end
	-- the server opens HG_ToolUse in ReplicatedStorage; a folder of the same name is accepted too
	-- Pass 33 round 06: resolve the remote before ready spends the local cooldown.
	local use = ReplicatedStorage:FindFirstChild("HG_ToolUse")
	if not use then
		local folder = ReplicatedStorage:FindFirstChild("HG_ToolRemotes")
		-- Pass 43 round 6: a non-Instance remotes folder must not call FindFirstChild.
		if folder ~= nil and typeof(folder) ~= "Instance" then
			folder = nil
		end
		use = folder and folder:FindFirstChild("HG_ToolUse")
	end
	-- Pass 54 round 07: a non-Instance HG_ToolUse child must not reach :IsA.
	if use ~= nil and typeof(use) ~= "Instance" then
		use = nil
	end
	if not (use and use:IsA("RemoteEvent")) then
		return
	end
	if not ready(id, tool) then
		return
	end
	use:FireServer(id)
	-- one line so the log shows the tap reached us
	print(string.format("[Tool] %s used from %s", id, source))
end

local function onAction(_name: string, state: Enum.UserInputState)
	if state == Enum.UserInputState.Begin then
		useTool("binding")
	end
	return Enum.ContextActionResult.Pass
end

-- false: no touch button. This is the owner's rule, and it is the only safe value here.
-- Pass 168: Q stays free for the world TakePrompt; right click and ButtonY only.
ContextActionService:BindAction("HG_Use", onAction, false,
	Enum.UserInputType.MouseButton2, Enum.KeyCode.ButtonY)

-- the desktop second trigger, hooked once per tool so a re-equip does not stack connections
local hooked: { [Tool]: boolean } = {}

local function hookTool(tool: Instance)
	-- Pass 36 round 04: a non-Instance tool must not call :IsA.
	if typeof(tool) ~= "Instance" then
		return
	end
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

-- ---------------------------------------------------------------- what the server says, shown on the client
local function handleOf(tool: Tool): BasePart?
	-- Pass 41 round 08: a non-Instance tool must not be read for a Handle.
	if typeof(tool) ~= "Instance" then
		return nil
	end
	local h = tool:FindFirstChild("Handle")
	if h and h:IsA("BasePart") then
		return h
	end
	return nil
end

local lanternLight: PointLight? = nil
local spyglassBase: number? = nil
local spyglassCamera: Camera? = nil
local shieldHandle: BasePart? = nil
local shieldTool: Tool? = nil
local shieldBase: Color3? = nil

local function showLantern(onNow: boolean)
	local tool = if onNow then equippedTool() else nil
	local id = tool and tool:GetAttribute("ToolId")
	local handle = if id == "lantern" then handleOf(tool) else nil
	if not handle then
		if lanternLight then
			lanternLight:Destroy()
			lanternLight = nil
		end
		return
	end
	if lanternLight and lanternLight.Parent == handle then
		if not lanternLight.Enabled or lanternLight.Brightness ~= 1.15 then
			lanternLight.Enabled = true
			lanternLight.Brightness = 1.15
		end
		return
	end
	if lanternLight then
		lanternLight:Destroy()
	end
	local light = Instance.new("PointLight")
	light.Name = "HG_LanternLight"
	light.Color = Color3.fromRGB(255, 214, 150)
	light.Brightness = 1.15
	light.Range = 22
	light.Shadows = false
	light.Enabled = true
	light.Parent = handle
	lanternLight = light
end

local function showSpyglass(onNow: boolean)
	local camera = workspace.CurrentCamera
	-- Pass 36 round 18: a non-Instance CurrentCamera must not be read for FieldOfView.
	if typeof(camera) ~= "Instance" then
		camera = nil
	end
	-- Pass 55 round 12: a non-Camera CurrentCamera must not be read for FieldOfView.
	if camera ~= nil and typeof(camera) == "Instance" and not camera:IsA("Camera") then
		camera = nil
	end
	if onNow and camera then
		-- Pass 7 round 4: follow the live camera. A camera swap restores the old camera and saves the
		-- new camera's own base FOV before zooming it, so neither camera is left wrong.
		if spyglassCamera ~= camera then
			if spyglassCamera and spyglassBase then
				-- Pass 56 round 19: a malformed stored FOV must not be restored on a camera swap.
				if type(spyglassBase) == "number" and spyglassBase == spyglassBase and math.abs(spyglassBase) ~= math.huge then
					spyglassCamera.FieldOfView = spyglassBase
				end
			end
			spyglassCamera = camera
			spyglassBase = camera.FieldOfView
		elseif not spyglassBase then
			spyglassBase = camera.FieldOfView
		end
		if camera.FieldOfView ~= 24 then
			camera.FieldOfView = 24
		end
	elseif spyglassBase then
		local cam = spyglassCamera or camera or workspace.CurrentCamera
		-- Pass 42 round 16: a non-Instance Camera must not be read for FieldOfView.
		if cam ~= nil and typeof(cam) ~= "Instance" then
			cam = nil
		end
		-- Pass 55 round 13: a non-Camera restore camera must not be read for FieldOfView.
		if cam ~= nil and typeof(cam) == "Instance" and not cam:IsA("Camera") then
			cam = nil
		end
		-- Pass 44 round 12: a non-number, NaN or infinite stored FOV must not be restored.
		local base = spyglassBase
		if type(base) ~= "number" or base ~= base or math.abs(base) == math.huge then
			base = nil
		end
		if cam and base then
			cam.FieldOfView = base
		end
		spyglassBase = nil
		spyglassCamera = nil
	end
end

local function restoreShield()
	if shieldHandle then
		local base = if shieldTool then shieldTool:GetAttribute("BaseColour") else nil
		if typeof(base) ~= "Color3" then
			base = shieldBase
		end
		if shieldHandle.Parent and typeof(base) == "Color3" and shieldHandle.Color ~= base then
			shieldHandle.Color = base
		end
	end
	shieldHandle = nil
	shieldTool = nil
	shieldBase = nil
end

local function showShield(blocking: boolean)
	local tool = equippedTool()
	local id = tool and tool:GetAttribute("ToolId")
	local handle = if id == "shield" then handleOf(tool) else nil
	local base = if tool then tool:GetAttribute("BaseColour") else nil
	if not handle or not tool or typeof(base) ~= "Color3" then
		-- Pass 7 round 5: unequipping or swapping away from a blocking shield restores the old handle.
		restoreShield()
		return
	end
	if shieldHandle ~= handle then
		restoreShield()
		shieldHandle = handle
		shieldTool = tool
		shieldBase = base
	end
	local wanted = if blocking then Color3.fromRGB(206, 214, 226) else base
	if handle.Color ~= wanted then
		handle.Color = wanted
	end
end

local function sync()
	local tool = equippedTool()
	local id = if tool then tool:GetAttribute("ToolId") else nil
	showLantern(id == "lantern" and player:GetAttribute("LanternOn") == true)
	showSpyglass(id == "spyglass" and player:GetAttribute("SpyglassOn") == true)
	showShield(id == "shield" and player:GetAttribute("Blocking") == true)
end
syncHook = sync

-- ---------------------------------------------------------------- event wiring
local watched: { [Tool]: boolean } = {}

local function watchTool(tool: Instance)
	-- Pass 36 round 16: a non-Instance tool must not call :IsA.
	if typeof(tool) ~= "Instance" then
		return
	end
	if not tool:IsA("Tool") or watched[tool] then
		return
	end
	watched[tool] = true
	hookTool(tool)
	tool:GetAttributeChangedSignal("ToolId"):Connect(function()
		hookTool(tool)
		sync()
	end)
	tool:GetAttributeChangedSignal("BaseColour"):Connect(sync)
end

local watchedChar: Model? = nil
local charConns = {}

local function disconnectChar()
	for _, c in ipairs(charConns) do
		c:Disconnect()
	end
	table.clear(charConns)
end

local function watchCharacter(char: Model?)
	-- Pass 36 round 17: a non-Instance character must not be read for children.
	if char ~= nil and typeof(char) ~= "Instance" then
		return
	end
	if watchedChar == char then
		return
	end
	disconnectChar()
	watchedChar = char
	if char then
		for _, child in ipairs(char:GetChildren()) do
			watchTool(child)
		end
		table.insert(charConns, char.ChildAdded:Connect(function(child)
			watchTool(child)
			sync()
		end))
		table.insert(charConns, char.ChildRemoved:Connect(function()
			sync()
		end))
	end
	sync()
end

player:GetAttributeChangedSignal("LanternOn"):Connect(sync)
player:GetAttributeChangedSignal("SpyglassOn"):Connect(sync)
player:GetAttributeChangedSignal("Blocking"):Connect(sync)
if workspace.GetPropertyChangedSignal then
	workspace:GetPropertyChangedSignal("CurrentCamera"):Connect(sync)
end

player.CharacterAdded:Connect(watchCharacter)
if player.Character then
	watchCharacter(player.Character)
end
player.CharacterRemoving:Connect(function()
	showLantern(false)
	showSpyglass(false)
	showShield(false)
end)

print("[Tool] input ready: HG_Use bound to right click and ButtonY, event-driven tool views, pickaxe left to HG_Swing")
return "ToolInput ready"
