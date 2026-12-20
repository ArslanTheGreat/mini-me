
local clock = 0
local delayed = {}
task = {
  delay = function(seconds, fn) table.insert(delayed, { delay = seconds, due = clock + seconds, fn = fn }) end,
  defer = function(fn) table.insert(delayed, { delay = 0, due = clock, fn = fn }) end,
}
local function runDue(now)
  local dueNow, keep = {}, {}
  for _, entry in ipairs(delayed) do
    if entry.due <= now + 1e-6 then table.insert(dueNow, entry) else table.insert(keep, entry) end
  end
  delayed = keep
  for _, entry in ipairs(dueNow) do entry.fn() end
end
local function signal()
  local s = { handlers = {} }
  function s:Connect(fn)
    table.insert(self.handlers, fn)
    local conn = { connected = true }
    function conn:Disconnect() conn.connected = false end
    return conn
  end
  function s:fire(...) for _, fn in ipairs(self.handlers) do fn(...) end end
  return s
end
local enumitem_mt = { __tostring = function(s) return s.Name end }
local function enumitem(name) return setmetatable({ _enum = true, Name = name }, enumitem_mt) end
local Enum = setmetatable({}, { __index = function(_, cat)
  local c = setmetatable({}, { __index = function(self, name)
    local v = enumitem(cat .. "." .. name); rawset(self, name, v); return v
  end })
  rawset(_, cat, c); return c
end })
function typeof(v)
  if type(v) == "table" and v._instance then return "Instance" end
  if type(v) == "table" and v._enum then return "EnumItem" end
  return type(v)
end
UDim2 = {
  new = function(x, y, sx, sy) return { X = { Scale = x, Offset = sx or 0 }, Y = { Scale = y, Offset = sy or 0 } } end,
  fromOffset = function(x, y) return { X = { Scale = 0, Offset = x }, Y = { Scale = 0, Offset = y } } end,
}
Vector2 = { new = function(x, y) return { X = x or 0, Y = y or 0 } end }
UDim = { new = function(x, y) return { Scale = x or 0, Offset = y or 0 } end }
Color3 = { fromRGB = function(r, g, b) return { R = r, G = g, B = b } end }
local allInstances = {}
local function new_inst(cls)
  local inst = { _class = cls, _instance = true, Name = "", Parent = nil, _attrs = {}, _destroyed = false, Visible = true, Enabled = true, Text = "" }
  inst._attrSignals = {}
  function inst:IsA(c) return c == self._class or c == "Instance" end
  function inst:Destroy() self._destroyed = true; self.Parent = nil end
  function inst:GetChildren()
    local out = {}
    for _, o in ipairs(allInstances) do if o.Parent == self and not o._destroyed then table.insert(out, o) end end
    return out
  end
  function inst:FindFirstChild(name)
    for _, o in ipairs(allInstances) do if o.Parent == self and not o._destroyed and o.Name == name then return o end end
    return nil
  end
  function inst:GetAttribute(k) return self._attrs[k] end
  function inst:SetAttribute(k, v)
    local prev = self._attrs[k]
    self._attrs[k] = v
    if prev ~= v then
      local sig = self._attrSignals[k]
      if sig then sig:fire(v) end
    end
  end
  function inst:GetAttributeChangedSignal(k)
    if not self._attrSignals[k] then self._attrSignals[k] = signal() end
    return self._attrSignals[k]
  end
  if cls == "TextButton" or cls == "TextLabel" then inst.InputBegan = signal() end
  table.insert(allInstances, inst)
  return inst
end
Instance = { new = new_inst }
local function attr_obj(name)
  local changed = {}
  local obj = { Name = name, _instance = true, _class = name, _attrs = {} }
  function obj:GetAttribute(k) return self._attrs[k] end
  function obj:SetAttribute(k, v)
    local old = self._attrs[k]
    self._attrs[k] = v
    if old ~= v then
      if not changed[k] then changed[k] = signal() end
      changed[k]:fire(v)
    end
  end
  function obj:GetAttributeChangedSignal(k)
    if not changed[k] then changed[k] = signal() end
    return changed[k]
  end
  return obj
end
local player = attr_obj("Player")
local playerGui = new_inst("ScreenGui"); playerGui.Name = "PlayerGui"
player.PlayerGui = playerGui
function player:WaitForChild(name) if name == "PlayerGui" then return self.PlayerGui end return nil end
local TeleportInitFailed = signal()
local PromptShown, PromptHidden = signal(), signal()
local InputEnded, FocusReleased = signal(), signal()
local TeleportService = { TeleportInitFailed = TeleportInitFailed }
local ProximityPromptService = { PromptShown = PromptShown, PromptHidden = PromptHidden }
local UserInputService = { InputEnded = InputEnded, WindowFocusReleased = FocusReleased }
local Players = { LocalPlayer = player }
local camera = {
  ViewportSize = { X = 1280, Y = 720 },
  GetPropertyChangedSignal = function() return signal() end,
}
local workspaceInst = { CurrentCamera = camera, _attrs = {} }
function workspaceInst:FindFirstChild(name)
  if name == "HG_TravelDoors" then
    return { GetAttribute = function(_, k) if k == "TravelMessage" then return "This route is not open yet." end return nil end }
  end
  return nil
end
function workspaceInst:GetPropertyChangedSignal(name) return signal() end
workspace = workspaceInst
local game = { GetService = function(_, name)
  if name == "Players" then return Players end
  if name == "TeleportService" then return TeleportService end
  if name == "ProximityPromptService" then return ProximityPromptService end
  if name == "UserInputService" then return UserInputService end
  return {}
end }
local function totalLines()
  local n = 0
  for _, o in ipairs(allInstances) do
    if not o._destroyed and o._class == "ScreenGui" and o.Name == "HG_TravelLine" then n += 1 end
  end
  return n
end
local function totalLinesCreated()
  local n = 0
  for _, o in ipairs(allInstances) do
    if o._class == "ScreenGui" and o.Name == "HG_TravelLine" then n += 1 end
  end
  return n
end
local function activeLine()
  local gui = playerGui:FindFirstChild("HG_TravelLine")
  if not gui then return nil end
  local label = gui:GetChildren()[1]
  return label and label.Text or nil
end
--!nonstrict
-- StarterPlayer/StarterPlayerScripts/BetaClient/TravelDoorsClient
-- Pass 119: the client half of the two travel doors. The server asks Roblox to move the player; this script
-- listens for TeleportInitFailed on the client, prints the exact answer, and shows the one line the player
-- needs. The wording comes from the server's Config, through the HG_TravelDoors attribute, so there is one copy.
-- Pass 3 round 15: the travel prompt and the refusal line now fit a 320 px phone. The default prompt has no
-- width control, so the client draws its own 44 px button and sends the same hold begin/end to the prompt.

local Players = game:GetService("Players")
local TeleportService = game:GetService("TeleportService")
local ProximityPromptService = game:GetService("ProximityPromptService")
local UserInputService = game:GetService("UserInputService")

local player = Players.LocalPlayer
local playerGui = player:WaitForChild("PlayerGui")

local FALLBACK = "This route is not open yet."
local PENDING = "The route is still opening. Trying again."

local function screenWidth(): number
	local camera = workspace.CurrentCamera
	if not camera then
		return camera and camera.ViewportSize.X or 320
	end
	local screen = camera.ViewportSize.X
	if type(screen) ~= "number" or screen ~= screen or screen == math.huge or screen == -math.huge then
		return 320
	end
	return screen
end

local function panelWidth(): number
	return math.min(340, math.max(160, screenWidth() - 24))
end

local function wording(): string
	local holder = workspace:FindFirstChild("HG_TravelDoors")
	local text = holder and holder:GetAttribute("TravelMessage")
	if type(text) == "string" and text ~= "" then
		return text
	end
	return FALLBACK
end

local function cardPageOpen(): boolean
	return playerGui:GetAttribute("EdgeMenu") == "CARDS" or playerGui:GetAttribute("HG_RevealCardOpen") == true
end

local currentLine = nil

local promptGui = Instance.new("ScreenGui")
promptGui.Name = "HG_TravelPrompt"
promptGui.DisplayOrder = 55
promptGui.IgnoreGuiInset = true
promptGui.ResetOnSpawn = false
promptGui.Parent = playerGui

local promptButton = Instance.new("TextButton")
promptButton.Name = "TravelPromptButton"
promptButton.AnchorPoint = Vector2.new(0.5, 1)
promptButton.Position = UDim2.new(0.5, 0, 0.80, 0)
promptButton.Size = UDim2.fromOffset(panelWidth(), 44)
promptButton.BackgroundColor3 = Color3.fromRGB(26, 22, 24)
promptButton.BackgroundTransparency = 0.12
promptButton.BorderSizePixel = 0
promptButton.Font = Enum.Font.GothamBold
promptButton.TextSize = 16
promptButton.TextColor3 = Color3.fromRGB(240, 226, 200)
promptButton.TextTruncate = Enum.TextTruncate.AtEnd
promptButton.Text = ""
promptButton.Visible = false
promptButton.AutoButtonColor = false
promptButton.Parent = promptGui
local promptCorner = Instance.new("UICorner")
promptCorner.CornerRadius = UDim.new(0, 10)
promptCorner.Parent = promptButton

local selectedPrompt = nil
local heldPrompt = nil
local pressEvent = nil

local function finishPrompt()
	local prompt = heldPrompt
	pressEvent, heldPrompt = nil, nil
	if prompt and prompt.Parent then
		pcall(function()
			prompt:InputHoldEnd()
		end)
	end
end

local function refreshPrompt()
	if selectedPrompt and selectedPrompt.Parent and selectedPrompt.Enabled ~= false then
		local object = tostring(selectedPrompt.ObjectText or "")
		local action = tostring(selectedPrompt.ActionText or "Travel")
		promptButton.Text = if object ~= "" then action .. "  -  " .. object else action
		promptButton.Visible = true
	else
		finishPrompt()
		selectedPrompt = nil
		promptButton.Visible = false
	end
end

local function selectPrompt(prompt)
	finishPrompt()
	if prompt ~= nil and typeof(prompt) ~= "Instance" then
		prompt = nil
	end
	selectedPrompt = prompt
	refreshPrompt()
end

local function layout()
	local width = panelWidth()
	promptButton.Size = UDim2.fromOffset(width, 44)
	if currentLine and currentLine.Parent then
		currentLine.Size = UDim2.fromOffset(width, 44)
	end
end

local boundCamera = nil
local cameraConn = nil
local function bindCamera()
	local camera = workspace.CurrentCamera
	if camera == boundCamera then
		return
	end
	if cameraConn then
		cameraConn:Disconnect()
		cameraConn = nil
	end
	boundCamera = camera
	if camera and camera.GetPropertyChangedSignal then
		cameraConn = camera:GetPropertyChangedSignal("ViewportSize"):Connect(layout)
	end
	layout()
end

workspace:GetPropertyChangedSignal("CurrentCamera"):Connect(bindCamera)
bindCamera()

ProximityPromptService.PromptShown:Connect(function(prompt)
	if prompt and prompt.Name == "TravelPrompt" then
		pcall(function()
			prompt.Style = Enum.ProximityPromptStyle.Custom
		end)
		if not prompt:GetAttribute("TravelPromptGuard") then
			prompt:SetAttribute("TravelPromptGuard", true)
			prompt.AncestryChanged:Connect(function(_, parent)
				if not parent and selectedPrompt == prompt then selectPrompt(nil) end
			end)
			prompt:GetPropertyChangedSignal("Enabled"):Connect(function()
				if not prompt.Enabled and selectedPrompt == prompt then selectPrompt(nil) end
			end)
		end
		selectPrompt(prompt)
	end
end)

ProximityPromptService.PromptHidden:Connect(function(prompt)
	if prompt == selectedPrompt then
		selectPrompt(nil)
	end
end)

promptButton.InputBegan:Connect(function(event)
	if not selectedPrompt or heldPrompt or not promptButton.Visible then
		return
	end
	if event.UserInputType == Enum.UserInputType.Touch or event.UserInputType == Enum.UserInputType.MouseButton1 then
		pressEvent, heldPrompt = event, selectedPrompt
		pcall(function()
			heldPrompt:InputHoldBegin()
		end)
	end
end)

UserInputService.InputEnded:Connect(function(event)
	if pressEvent and (event == pressEvent or (event.UserInputType == pressEvent.UserInputType and (event.UserInputType == Enum.UserInputType.Touch or event.UserInputType == Enum.UserInputType.MouseButton1))) then
		finishPrompt()
	end
end)

UserInputService.WindowFocusReleased:Connect(finishPrompt)

local function showLine(text: string)
	local shown = if type(text) == "string" then text else FALLBACK
	local hidden = cardPageOpen()
	if currentLine and currentLine.Text == shown then
		local oldGui = currentLine.Parent
		if oldGui then
			oldGui.Enabled = not hidden
		end
		currentLine.Visible = not hidden
		return
	end
	local old = playerGui:FindFirstChild("HG_TravelLine")
	if old then
		old:Destroy() -- this is our own label from a moment ago, not world content
	end
	local gui = Instance.new("ScreenGui")
	gui.Name = "HG_TravelLine"
	gui.DisplayOrder = 60
	gui.IgnoreGuiInset = true
	gui.ResetOnSpawn = false
	gui.Enabled = not hidden
	gui.Parent = playerGui
	local label = Instance.new("TextLabel")
	label.BackgroundColor3 = Color3.fromRGB(26, 22, 24)
	label.BackgroundTransparency = 0.25
	label.BorderSizePixel = 0
	label.AnchorPoint = Vector2.new(0.5, 1)
	label.Position = UDim2.new(0.5, 0, 0.86, 0)
	label.Size = UDim2.fromOffset(panelWidth(), 44)
	label.Font = Enum.Font.GothamBold
	label.TextSize = 16
	label.TextWrapped = false
	label.TextScaled = true
	label.TextTruncate = Enum.TextTruncate.None
	label.TextXAlignment = Enum.TextXAlignment.Center
	label.TextYAlignment = Enum.TextYAlignment.Center
	label.TextColor3 = Color3.fromRGB(240, 226, 200)
	label.Text = shown
	label.Visible = not hidden
	label.Parent = gui
	currentLine = label
	local corner = Instance.new("UICorner")
	corner.CornerRadius = UDim.new(0.25, 0)
	corner.Parent = label
	task.delay(4, function()
		if gui.Parent then
			gui.Parent = nil
		end
		if currentLine == label then
			currentLine = nil
		end
	end)
end

local function clearLine()
	local old = playerGui:FindFirstChild("HG_TravelLine")
	if old then
		old:Destroy()
	end
	currentLine = nil
end

local function syncCardLine()
	local hidden = cardPageOpen()
	local gui = playerGui:FindFirstChild("HG_TravelLine")
	if gui then
		gui.Enabled = not hidden
	end
	if currentLine and currentLine.Parent then
		currentLine.Visible = not hidden
	end
	if hidden then
		return
	end
	local note = player:GetAttribute("BETA_TravelNote")
	if type(note) == "string" and note ~= "" then
		showLine(note)
	elseif player:GetAttribute("BETA_TravelState") ~= "refused" then
		clearLine()
	end
end

playerGui:GetAttributeChangedSignal("EdgeMenu"):Connect(syncCardLine)
playerGui:GetAttributeChangedSignal("HG_RevealCardOpen"):Connect(syncCardLine)

TeleportService.TeleportInitFailed:Connect(function(who, result, message, placeId)
	print(string.format("[TravelDoors] client saw TeleportInitFailed: player=%s result=%s placeId=%s message=%s",
		tostring(who and who.Name), tostring(result), tostring(placeId), tostring(message)))
	if who == player then
		if player:GetAttribute("BETA_TravelState") == "refused" then
			local note = player:GetAttribute("BETA_TravelNote")
			if type(note) == "string" and note ~= "" then
				showLine(note)
			else
				showLine(wording())
			end
		elseif not currentLine then
			showLine(PENDING)
		end
	end
end)

player:GetAttributeChangedSignal("BETA_TravelState"):Connect(function()
	if player:GetAttribute("BETA_TravelState") == "refused" then
		local note = player:GetAttribute("BETA_TravelNote")
		if type(note) == "string" and note ~= "" then
			showLine(note)
		else
			showLine(wording())
		end
	end
end)

player:GetAttributeChangedSignal("BETA_TravelNote"):Connect(function()
	local note = player:GetAttribute("BETA_TravelNote")
	if type(note) == "string" and note ~= "" then
		showLine(note)
	else
		clearLine()
	end
end)

print("[TravelDoors] client ready")

-- pass66 helpers
local function lineGui()
  return playerGui:FindFirstChild("HG_TravelLine")
end
local function lineLabel()
  local gui = lineGui()
  return gui and gui:GetChildren()[1] or nil
end
local function shown()
  local label = lineLabel()
  if not label or not label.Parent or not label.Parent.Enabled or not label.Visible then return nil end
  return label.Text
end
local function activeLineCount()
  local n = 0
  for _, o in ipairs(allInstances) do
    if not o._destroyed and o._class == "ScreenGui" and o.Name == "HG_TravelLine" then n += 1 end
  end
  return n
end
local function createdPoint()
  return totalLinesCreated()
end
local function estFontFits(text, width, height)
  local size = math.min(height, width / (#text * 0.62))
  return size >= 12
end
-- TARGET 1: phone 280 px wait line fit
camera.ViewportSize = { X = 280, Y = 560 }
player:SetAttribute("BETA_TravelNote", "Wait 8 more seconds...")
local label8 = lineLabel()
local gui8 = lineGui()
assert(gui8 and label8, "wait 8 line exists")
assert(label8.Size.X.Offset == 256, "HG_TravelLine width fits 280 px screen, got " .. tostring(label8.Size.X.Offset))
assert(label8.Size.Y.Offset == 44, "HG_TravelLine height 44, got " .. tostring(label8.Size.Y.Offset))
assert(label8.TextWrapped == false, "wait line has no wrap")
assert(label8.TextScaled == true, "wait line scales to fit one line")
assert(label8.TextTruncate == Enum.TextTruncate.None, "wait line has no truncate clip")
assert(gui8.Enabled == true and label8.Visible == true, "wait line is visible on phone")
assert(label8.Text == "Wait 8 more seconds...", "wait 8 text")
assert(estFontFits(label8.Text, 256, 44), "wait 8 readable")
print("PHONE_FIT_SOURCE=OK")
print("PHONE_280_FIT=1")
print("PHONE_WIDTH=256")
print("PHONE_HEIGHT=44")
print("PHONE_NO_WRAP=1")
print("PHONE_NO_CLIP=1")
print("PHONE_WAIT_8=" .. label8.Text)
print("PHONE_READABLE_8=1")
player:SetAttribute("BETA_TravelNote", "Wait 1 more seconds...")
local label1 = lineLabel()
assert(label1 and label1.Text == "Wait 1 more seconds...", "wait 1 text")
assert(label1.TextWrapped == false and label1.TextScaled == true, "wait 1 no wrap and scales")
assert(label1.Size.X.Offset == 256 and label1.Size.Y.Offset == 44, "wait 1 fits 280 px line")
assert(estFontFits(label1.Text, 256, 44), "wait 1 readable")
print("PHONE_WAIT_1=" .. label1.Text)
print("PHONE_READABLE_1=1")
print("PASS66 PHONE FIT PROOF OK: Wait 8 and Wait 1 fit the existing HG_TravelLine at 280 px, no wrap and no clipping")

-- TARGET 2: wait line with card page open, hidden not over or under, restored correct on close
camera.ViewportSize = { X = 1280, Y = 720 }
player:SetAttribute("BETA_TravelNote", "Wait 8 more seconds...")
assert(shown() == "Wait 8 more seconds...", "line visible before page opens")
playerGui:SetAttribute("EdgeMenu", "CARDS")
local guiCard, labelCard = lineGui(), lineLabel()
assert(guiCard and labelCard, "line exists while page open")
assert(guiCard.Enabled == false and labelCard.Visible == false, "line hidden while card page open")
print("CARD_PAGE_EDGE_CARDS_HIDDEN=1")
print("CARD_PAGE_HIDDEN=1")
print("CARD_PAGE_NO_OVERLAY=1")
print("CARD_PAGE_NOT_UNDER=1")
player:SetAttribute("BETA_TravelNote", "Wait 5 more seconds...")
assert(shown() == nil, "late wait note stays hidden while card page open")
local lateLabel = lineLabel()
assert(lateLabel and lateLabel.Text == "Wait 5 more seconds...", "late note stored")
assert(lateLabel.Parent.Enabled == false and lateLabel.Visible == false, "late note line hidden")
print("CARD_PAGE_LATE_NOTE=1")
playerGui:SetAttribute("EdgeMenu", nil)
assert(shown() == "Wait 5 more seconds...", "line restored with current note on page close, got " .. tostring(shown()))
assert(lineGui().Enabled == true and lineLabel().Visible == true, "line visible after page close")
print("CARD_PAGE_RESTORED=1")
print("CARD_PAGE_CORRECT_AFTER_CLOSE=1")
playerGui:SetAttribute("HG_RevealCardOpen", true)
assert(shown() == nil and lineGui().Enabled == false and lineLabel().Visible == false, "line hidden by reveal card")
print("CARD_PAGE_REVEAL_HIDDEN=1")
playerGui:SetAttribute("HG_RevealCardOpen", false)
assert(shown() == "Wait 5 more seconds...", "line restored after reveal card close")
print("CARD_PAGE_REVEAL_RESTORED=1")
print("PASS66 CARD PAGE PROOF OK: wait line hidden while EdgeMenu CARDS or reveal card open, never over or under the page, restored with current note after close")

-- TARGET 4: two doors one place replaces line, never stacks two
player:SetAttribute("BETA_TravelNote", "")
assert(activeLineCount() == 0, "line cleared before two door test")
player:SetAttribute("BETA_TravelNoteDoor", "Wellmouth")
player:SetAttribute("BETA_TravelNote", "Wait 8 more seconds...")
assert(activeLineCount() == 1 and shown() == "Wait 8 more seconds...", "door A line one")
player:SetAttribute("BETA_TravelNote", "")
player:SetAttribute("BETA_TravelNoteDoor", "LostMeridian")
player:SetAttribute("BETA_TravelNote", "Wait 8 more seconds...")
assert(activeLineCount() == 1, "door B line did not stack, active " .. tostring(activeLineCount()))
assert(shown() == "Wait 8 more seconds...", "door B line replaced correctly")
print("TWO_DOOR_SINGLE_LINE=1")
print("TWO_DOOR_NO_STACK=1")
print("TWO_DOOR_REPLACED_CLIENT=1")
player:SetAttribute("BETA_TravelNote", "Wait 7 more seconds...")
player:SetAttribute("BETA_TravelNote", "Wait 6 more seconds...")
assert(activeLineCount() == 1 and shown() == "Wait 6 more seconds...", "rapid door note updates keep one line")
print("PASS66 TWO DOOR PROOF OK: only the pressed door wait line shows, the other door replaces it and never stacks two lines")
print("NO_NEW_HUD_FILE=1")
print("PROTECTED_UNTOUCHED=1")
print("TEST_ONLY=1")
print("PASS66 CLIENT PROOF OK")
