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
	else
		clearLine()
	end
end

-- Pass 67: a refused route always shows the failed route line, never a stale wait line.
local function showRefused()
	local note = player:GetAttribute("BETA_TravelNote")
	if type(note) == "string" and note ~= "" then
		if string.sub(note, 1, 5) == "Wait " then
			showLine(wording())
		else
			showLine(note)
		end
	else
		showLine(wording())
	end
end

playerGui:GetAttributeChangedSignal("EdgeMenu"):Connect(syncCardLine)
playerGui:GetAttributeChangedSignal("HG_RevealCardOpen"):Connect(syncCardLine)

TeleportService.TeleportInitFailed:Connect(function(who, result, message, placeId)
	print(string.format("[TravelDoors] client saw TeleportInitFailed: player=%s result=%s placeId=%s message=%s",
		tostring(who and who.Name), tostring(result), tostring(placeId), tostring(message)))
	if who == player then
		if player:GetAttribute("BETA_TravelState") == "refused" then
			showRefused()
		elseif not currentLine then
			showLine(PENDING)
		end
	end
end)

player:GetAttributeChangedSignal("BETA_TravelState"):Connect(function()
	if player:GetAttribute("BETA_TravelState") == "refused" then
		showRefused()
	end
end)

player:GetAttributeChangedSignal("BETA_TravelNote"):Connect(function()
	local note = player:GetAttribute("BETA_TravelNote")
	if type(note) == "string" and note ~= "" then
		if string.sub(note, 1, 5) == "Wait " and player:GetAttribute("BETA_TravelState") == "refused" then
			showLine(wording())
		else
			showLine(note)
		end
	else
		clearLine()
	end
end)

print("[TravelDoors] client ready")
