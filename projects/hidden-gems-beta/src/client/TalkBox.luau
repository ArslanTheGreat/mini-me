--!nonstrict
-- StarterPlayer/StarterPlayerScripts/BetaClient/TalkBox
-- Pass 147: the NPC talk box, measured against `docs/UI-CONTRACT.md` and `docs/UI-SPEC` rules.
--
-- The rules this file keeps:
--   * ONE box. A new press replaces the lines; lines never stack.
--   * SHORT: at most three lines, each at most 46 letters. Never a wall of text.
--   * PHONE FIRST: the box is `min(340, screen - 24)` wide - 296 px at 320 px wide - the same rule as the bag.
--   * ONE CLOSE: the shared `CloseButton`, 100 x 26, top right, 6 px inside. No panel close is drawn here.
--   * FOUR WAYS OUT, the same four as the bag: the CLOSE button, a tap outside the box, Escape, and the bag
--     key (the bag opens and this box hides, so the key's effect is to close the talk).
--   * TALKING STOPS THE WALK: the player's own Humanoid is put to WalkSpeed 0 while the box is up and the
--     speed it had is given back when the box closes.
--   * THE TEXT IS THE CARD NAME TEXT: BuilderSansBold at `HudLayout.CARD_NAME` (16 px), the same as a card name.
--   * One line a press, up to three, then a single "…" press closes. The "…" is a button in the box, and a
--     second press on the same NPC's prompt closes it too.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local UserInputService = game:GetService("UserInputService")

local player = Players.LocalPlayer
-- Pass 38 round 18: guard the PlayerGui wait inside pcall.
local playerGui = nil
local okPlayerGui = pcall(function()
	playerGui = player:WaitForChild("PlayerGui")
end)
if not okPlayerGui then
	playerGui = nil
end
-- Pass 52 round 25: bound the shared HUD waits so a late folder cannot hang talk box boot.
local Shared = ReplicatedStorage:WaitForChild("Shared", 10)
local HudLayout = if Shared then require(Shared:WaitForChild("HudLayout", 5)) else nil
local CloseButton = if Shared then require(Shared:WaitForChild("CloseButton", 5)) else nil
if not HudLayout or not CloseButton then
	return {}
end

local TalkBox = {}

local MAX_LINES = 3
local MAX_LINE = 46
local MAX_NAME = 18
local MAX_SCAN = 60
local MAX_TOTAL_LINES = 24
local IDLE_SECONDS = 20
local FALLBACK_WALK = 18
local FONT = Enum.Font.BuilderSansBold
local TEXT = HudLayout.CARD_NAME

local screen = nil
local catcher = nil
local box = nil
local who = nil
local rows = {}
local more = nil
local shown = {}
local hideAt = 0
local savedWalk = nil
local savedHumanoid = nil
local remote = nil
local boundRemote = nil
local boundConnection = nil
local quietClose = false
-- Pass 46 round 05: extra lines and the current page for long conversations.
local moreLines = {}
local pageStart = 1
local suppressNextHide = false
-- Pass 54 target 2: a walk-away or death close must not be swallowed by the More paging flag.
local forceHide = false
-- Pass 46 round 04: where the player stood when the talk opened.
local talkAnchor = nil
-- Pass 48: panelOpen is defined lower in the file; say uses this alias so a talk refused over
-- an open panel never shows the box or freezes the player for a frame.
local blockedByPanel: any = nil

local function humanoid()
	-- Pass 19 round 15: read player.Character inside pcall.
	local okRead, character = pcall(function()
		return player.Character
	end)
	if not okRead then
		character = nil
	end
	if not character then
		return nil
	end
	-- Pass 14 round 14: a malformed character value is ignored before FindFirstChildOfClass.
	local okChar, hum = pcall(function()
		return character:FindFirstChildOfClass("Humanoid")
	end)
	return if okChar then hum else nil
end

-- Pass 56 target 3: while the player is riding (board, skates, bike or a seat) a first-time talk
-- hint must not stop the ride. Read the live ride signals without writing anything.
local function ridingNow(): boolean
	local okRide, riding = pcall(function()
		if player:GetAttribute("HG_Riding") == true then
			return true
		end
		local ride = player:GetAttribute("HG_Ride")
		if type(ride) == "string" and ride ~= "" then
			return true
		end
		local ch = player.Character
		local chr = ch and ch:GetAttribute("HG_Ride")
		if type(chr) == "string" and chr ~= "" then
			return true
		end
		local hum = ch and ch:FindFirstChildOfClass("Humanoid")
		return hum ~= nil and hum.Sit == true
	end)
	return okRide and riding == true
end

-- Pass 61 target 2: snapshot the ride before talk changes and restore it after close if anything moved.
local RIDE_ATTRIBUTES = { "HG_Ride", "HG_RideSpeed", "HG_RideBlocked", "HG_Gliding" }
local function captureRideState()
	local snap = nil
	pcall(function()
		if not ridingNow() then
			return
		end
		snap = { player = {}, character = {} }
		for _, name in ipairs(RIDE_ATTRIBUTES) do
			snap.player[name] = player:GetAttribute(name)
		end
		local ch = player.Character
		if ch then
			for _, name in ipairs(RIDE_ATTRIBUTES) do
				snap.character[name] = ch:GetAttribute(name)
			end
		end
	end)
	return snap
end
local function restoreRideState(snap)
	if snap == nil then
		return
	end
	pcall(function()
		for _, name in ipairs(RIDE_ATTRIBUTES) do
			if player:GetAttribute(name) ~= snap.player[name] then
				player:SetAttribute(name, snap.player[name])
			end
		end
		local ch = player.Character
		if ch then
			for _, name in ipairs(RIDE_ATTRIBUTES) do
				if ch:GetAttribute(name) ~= snap.character[name] then
					ch:SetAttribute(name, snap.character[name])
				end
			end
		end
	end)
end
-- Pass 62 target 3: keep the snapshot from talk open so a bump or jump mid talk cannot replace it.
local talkRideSnap = nil

local function finiteNumber(value, fallback: number): number
	if type(value) ~= "number" or value ~= value or value == math.huge or value == -math.huge then
		return fallback
	end
	return value
end

local function viewport()
	-- Pass 15 round 17: read the camera ViewportSize inside pcall so a malformed camera is ignored.
	local okSize, size = pcall(function()
		return workspace.CurrentCamera and workspace.CurrentCamera.ViewportSize or nil
	end)
	if not okSize or size == nil then
		-- Pass 39 round 01: guard the fallback viewport size build inside pcall.
		pcall(function()
			size = Vector2.new(1280, 720)
		end)
	end
	-- Pass 12 round 11: read a malformed ViewportSize inside pcall before using its fields.
	local ok, sx, sy = pcall(function()
		return size.X, size.Y
	end)
	local w = if ok then finiteNumber(sx, 1280) else 1280
	local h = if ok then finiteNumber(sy, 720) else 720
	return HudLayout.viewport(w, h)
end

local function tooLong(text, limit)
	-- Pass 31 round 01: guard the utf8.len call inside pcall.
	local okN, n = pcall(utf8.len, text)
	if not okN or n == nil then
		return #text > limit
	end
	return n > limit
end

local function clipChars(text, limit)
	-- Pass 31 round 02: guard the utf8.len call inside pcall.
	local okN, n = pcall(utf8.len, text)
	if not okN or n == nil or n <= limit then
		return text
	end
	-- Pass 40 round 01: guard the clip offset read inside pcall.
	local okStop, stop = pcall(function()
		local stop = utf8.offset(text, limit + 1)
		return stop
	end)
	if not okStop then
		stop = nil
	end
	if not stop then
		return text
	end
	return string.sub(text, 1, stop - 1)
end

local function short(text)
	-- Pass 40 round 02: guard the text collapse inside pcall.
	local okOne, one = pcall(function()
		local one = string.gsub(tostring(text or ""), "%s+", " ")
		return one
	end)
	if not okOne or type(one) ~= "string" then
		one = ""
	end
	-- Pass 41 round 01: guard the short edge trims inside pcall.
	pcall(function()
		one = string.gsub(one, "^%s+", "")
		one = string.gsub(one, "%s+$", "")
	end)
	-- Pass 40 round 03: guard the punctuation cleanup inside pcall.
	local okClean, clean = pcall(function()
		local clean = string.gsub(one, "[,;:]+$", "")
		return clean
	end)
	if not okClean or type(clean) ~= "string" then
		clean = one
	end
	if clean ~= one then
		-- Pass 41 round 02: guard the clean trim inside pcall.
		pcall(function()
			one = string.gsub(clean, "%s+$", "")
		end)
		if one ~= "" and not string.match(one, "[%.%!%?]$") then
			-- Pass 43 round 01: guard the short line period suffix inside pcall.
			pcall(function()
				one = one .. "."
			end)
		end
	end
	if tooLong(one, MAX_LINE) then
		local cut = clipChars(one, MAX_LINE - 1)
		local space = string.match(cut, "^(.*)%s")
		if space and #space > 0 then
			cut = space
		end
		-- Pass 41 round 03: guard the cut punctuation cleanup inside pcall.
		pcall(function()
			cut = string.gsub(cut, "[,;:]+$", "")
		end)
		if cut == "" then
			one = ""
		elseif string.match(cut, "[%.%!%?]$") then
			one = cut
		else
			-- Pass 44 round 01: guard the short cut period suffix inside pcall.
			pcall(function()
				one = cut .. "."
			end)
		end
	end
	return one
end

local function shortName(text)
	local one = string.gsub(tostring(text or ""), "%s+", " ")
	-- Pass 42 round 01: guard the short name edge trims inside pcall.
	pcall(function()
		one = string.gsub(one, "^%s+", "")
		one = string.gsub(one, "%s+$", "")
	end)
	if tooLong(one, MAX_NAME) then
		local cut = clipChars(one, MAX_NAME)
		local space = string.match(cut, "^(.*)%s")
		if space and #space > 0 then
			-- Pass 44 round 02: guard adopting the clipped name word boundary inside pcall.
			pcall(function()
				cut = space
			end)
		end
		-- Pass 40 round 04: guard the clipped name trim inside pcall.
		pcall(function()
			cut = string.gsub(cut, "%s+$", "")
		end)
		-- Pass 42 round 02: guard the clipped name punctuation cleanup inside pcall.
		pcall(function()
			cut = string.gsub(cut, "[,;:]+$", "")
		end)
		-- Pass 45 round 03: keep the added ellipsis inside the name cap so the header never spills.
		if tooLong(cut, MAX_NAME - 3) then
			pcall(function()
				cut = clipChars(cut, MAX_NAME - 3)
			end)
			local capWord = string.match(cut, "^(.*)%s")
			if capWord and #capWord > 0 then
				pcall(function()
					cut = capWord
				end)
			end
			pcall(function()
				cut = string.gsub(cut, "%s+$", "")
			end)
		end
		-- Pass 22 round 01: fall back to Villager when the clipped name is only punctuation.
		if cut == "" then
			one = ""
		else
			one = cut .. "..."
		end
	else
		-- Pass 42 round 03: guard the short name punctuation cleanup inside pcall.
		pcall(function()
			one = string.gsub(one, "[,;:]+$", "")
		end)
	end
	return one
end

local function stopWalk()
	-- Pass 38 round 19: guard the stopWalk humanoid call inside pcall.
	local okHum, hum = pcall(humanoid)
	if not okHum then
		hum = nil
	end
	if not hum then
		return
	end
	-- Pass 56 target 3: do not zero walk speed while the player is riding.
	if ridingNow() then
		pcall(function()
			box:SetAttribute("TalkWalk", -1)
		end)
		return
	end
	if not savedHumanoid or savedHumanoid ~= hum then
		savedHumanoid = hum
		savedWalk = nil
		-- Pass 17 round 12: read the Humanoid WalkSpeed inside pcall.
		local okSpeed, speed = pcall(function()
			return hum.WalkSpeed
		end)
		if okSpeed and type(speed) == "number" and speed == speed and speed > 0 and speed ~= math.huge and speed ~= -math.huge then
			savedWalk = speed
		else
			savedWalk = FALLBACK_WALK
		end
	end
	pcall(function()
		if hum.WalkSpeed ~= 0 then
			hum.WalkSpeed = 0
		end
	end)
	-- Pass 23 round 04: guard the TalkWalk attribute write inside pcall.
	pcall(function()
		box:SetAttribute("TalkWalk", 0)
	end)
end

local function giveWalkBack()
	-- Pass 38 round 20: guard the giveWalkBack humanoid call inside pcall.
	local okHum, hum = pcall(humanoid)
	if not okHum then
		hum = nil
	end
	-- Pass 56 target 3: closing a hint while riding must not overwrite the ride speed.
	local riding = ridingNow()
	-- Pass 12 round 12: never restore a non-finite saved walk speed.
	if not riding and type(savedWalk) == "number" and savedWalk == savedWalk and math.abs(savedWalk) ~= math.huge
		and savedHumanoid and savedHumanoid == hum then
		-- Pass 18 round 19: guard the live Parent read and the WalkSpeed write inside pcall.
		local okParent, alive = pcall(function()
			return hum.Parent
		end)
		if okParent and alive then
			pcall(function()
				hum.WalkSpeed = savedWalk
			end)
		end
	end
	savedWalk = nil
	savedHumanoid = nil
	if box then
		-- Pass 19 round 14: read the restored WalkSpeed inside pcall for the TalkWalk attribute.
		local walk = -1
		if hum then
			local okWalk, speed = pcall(function()
				return hum.WalkSpeed
			end)
			if okWalk and type(speed) == "number" and speed == speed and math.abs(speed) ~= math.huge then
				-- Pass 44 round 03: guard storing the restored walk speed inside pcall.
				pcall(function()
					walk = speed
				end)
			end
		end
		-- Pass 23 round 05: guard the TalkWalk restore attribute write inside pcall.
		pcall(function()
			box:SetAttribute("TalkWalk", walk)
		end)
	end
end

-- The four ways out all land here.
function TalkBox.hide()
	if not box then
		return
	end
	-- Pass 46 round 05: the More button pages before it finally closes.
	if suppressNextHide and not forceHide then
		suppressNextHide = false
		return
	end
	-- Pass 24 round 01: guard the open-state box.Visible read inside pcall.
	local okOpen, wasOpen = pcall(function()
		local wasOpen = box ~= nil and box.Visible
		return wasOpen
	end)
	if not okOpen then
		wasOpen = false
	end
	if box then
		-- Pass 23 round 01: guard the box visibility write on a malformed UI.
		pcall(function()
			box.Visible = false
		end)
	end
	if catcher then
		-- Pass 23 round 01: guard the catcher visibility write on a malformed UI.
		pcall(function()
			catcher.Visible = false
		end)
	end
	hideAt = 0
	talkAnchor = nil
	-- Tell the server the box was closed by hand, so the next E press opens fresh lines.
	-- Pass 26 round 04: guard the close-message eligibility check inside pcall.
	local okClose, canClose = pcall(function()
		if wasOpen and remote and type(remote.FireServer) == "function" then
			return true
		end
		return false
	end)
	if okClose and canClose then
		if not quietClose then
			pcall(function()
				remote:FireServer("closed")
			end)
		end
	end
	-- Pass 61 target 2: closing a talk leaves the ride exactly as it was.
	local rideBeforeHide = captureRideState()
	-- Pass 32 round 19: guard the giveWalkBack call inside pcall.
	pcall(function()
		giveWalkBack()
	end)
	restoreRideState(rideBeforeHide)
	-- Pass 62 target 3: undo any mid-talk bump or jump write and restore the pre-talk ride state.
	if talkRideSnap ~= nil then
		restoreRideState(talkRideSnap)
		talkRideSnap = nil
	end
	-- Pass 23 round 02: guard the talk box attribute clears on a malformed box.
	pcall(function()
		box:SetAttribute("TalkOpen", false)
		box:SetAttribute("TalkLines", 0)
		box:SetAttribute("TalkWho", "")
		box:SetAttribute("TalkSpeaker", "")
		box:SetAttribute("TalkText", "")
		box:SetAttribute("TalkClear", false)
	end)
	-- Pass 49: closing on the final page clears the page attributes too.
	pcall(function()
		box:SetAttribute("TalkPage", 0)
		box:SetAttribute("TalkPages", 0)
	end)
	if who then
		-- Pass 22 round 02: guard clearing the speaker and rows on a malformed label.
		pcall(function()
			who.Text = ""
		end)
	end
	for index = 1, MAX_LINES do
		pcall(function()
			rows[index].Text = ""
		end)
	end
	moreLines = {}
	pageStart = 1
end

local function build()
	-- Pass 52 round 26: no PlayerGui after the timeout means no screen build, not a nil parent error.
	if not playerGui then
		return
	end
	-- Pass 29 round 01: guard creating, naming and styling the talk screen inside pcall.
	-- Pass 37 round 01: guard screen creation, naming and config inside pcall.
	local okScreen = pcall(function()
		screen = Instance.new("ScreenGui")
		screen.Name = "HG_TalkScreen"
		screen.ResetOnSpawn = false
		screen.IgnoreGuiInset = true
		screen.DisplayOrder = 41
	end)
	if not okScreen then
		screen = nil
	end
	-- Pass 26 round 03: guard attaching the talk screen inside pcall.
	pcall(function()
		screen.Parent = playerGui
	end)

	-- a tap outside the box: a full screen catcher BEHIND the box, so the box is never under its own catcher
	-- Pass 27 round 02: guard creating, naming and attaching the catcher inside pcall.
	local okCatcher = pcall(function()
		catcher = Instance.new("TextButton")
		catcher.Name = "HG_TalkCatcher"
		catcher.BackgroundTransparency = 1
		catcher.Text = ""
		-- Pass 49: a tap outside must not flash the full-screen catcher grey.
		catcher.AutoButtonColor = false
		-- Pass 50: the catcher is Active so outside taps close on phone and PC.
		catcher.Active = true
		catcher.Size = UDim2.fromScale(1, 1)
		catcher.ZIndex = 1
		catcher.Visible = false
		catcher.Parent = screen
	end)
	if not okCatcher then
		catcher = nil
	end
	-- Pass 25 round 01: guard the catcher close connection inside pcall.
	pcall(function()
		catcher.Activated:Connect(TalkBox.hide)
	end)

	-- Pass 29 round 02: guard creating, naming and styling the talk box inside pcall.
	local okBox = pcall(function()
		box = Instance.new("Frame")
		box.Name = "HG_TalkBox"
		box.Visible = false
		box.ZIndex = 2
		box.BackgroundColor3 = Color3.fromRGB(18, 20, 26)
		box.BackgroundTransparency = 0.08
		box.BorderSizePixel = 0
	end)
	if not okBox then
		box = nil
	end
	-- Pass 49: the box takes the tap, so a tap on the box never falls through to the catcher.
	pcall(function()
		box.Active = true
	end)
	-- Pass 26 round 03: guard attaching the talk box inside pcall.
	pcall(function()
		box.Parent = screen
	end)
	-- Pass 27 round 03: guard creating and attaching the box decorations inside pcall.
	local okDecor = pcall(function()
		local corner = Instance.new("UICorner")
		corner.CornerRadius = UDim.new(0, 10)
		corner.Parent = box
		local stroke = Instance.new("UIStroke")
		stroke.Color = Color3.fromRGB(186, 146, 84)
		stroke.Parent = box
	end)

	-- Pass 27 round 04: guard creating, naming and attaching the speaker label inside pcall.
	local okWhoMake = pcall(function()
		who = Instance.new("TextLabel")
		who.Name = "Who"
		who.BackgroundTransparency = 1
		who.Position = UDim2.new(0, 12, 0, 6)
		who.Size = UDim2.new(1, -(CloseButton.W + CloseButton.INSET * 2 + 12), 0, 26)
		who.Font = FONT
		who.TextSize = TEXT
		who.TextXAlignment = Enum.TextXAlignment.Left
		who.TextColor3 = Color3.fromRGB(255, 196, 96)
		who.ZIndex = 3
		who.Text = ""
		-- Pass 45 round 04: scale the speaker label inside the close-button gap.
		who.TextScaled = true
		local whoLimit = Instance.new("UITextSizeConstraint")
		whoLimit.MaxTextSize = TEXT
		whoLimit.Parent = who
		who.Parent = box
	end)
	if not okWhoMake then
		who = nil
	end

	-- Pass 20 round 13: a thin gold rule under the revealed name separates speaker from dialog.
	-- Pass 28 round 19: guard the divider rule creation, styling and attachment inside pcall.
	-- Pass 37 round 02: guard creating, sizing and attaching the speaker rule inside pcall.
	local okRule = pcall(function()
		local rule = Instance.new("Frame")
		rule.Name = "WhoRule"
		rule.BackgroundColor3 = Color3.fromRGB(186, 146, 84)
		rule.BackgroundTransparency = 0.35
		rule.BorderSizePixel = 0
		rule.Position = UDim2.new(0, 12, 0, 31)
		rule.Size = UDim2.new(1, -24, 0, 1)
		rule.ZIndex = 3
		rule.Parent = box
	end)
	if not okRule then
		-- Pass 39 round 02: guard the speaker rule failure warn inside pcall.
		pcall(function()
			warn("[TalkBox] who rule failed")
		end)
	end

	for index = 1, MAX_LINES do
		-- Pass 27 round 05: guard creating and attaching each line row inside pcall.
		local okRow = pcall(function()
			local row = Instance.new("TextLabel")
			row.Name = "Line" .. index
			row.BackgroundTransparency = 1
			row.Position = UDim2.fromOffset(12, 34 + (index - 1) * 20)
			-- Pass 45 round 02: keep the third row clear of the More button.
			row.Size = UDim2.new(1, if index == MAX_LINES then -62 else -24, 0, 20)
			row.Font = FONT
			row.TextSize = TEXT
			-- Pass 45 round 01: scale each line to one row so long lines never wrap and clip.
			row.TextWrapped = false
			row.TextScaled = true
			row.TextXAlignment = Enum.TextXAlignment.Left
			row.TextColor3 = Color3.fromRGB(245, 241, 230)
			row.ZIndex = 3
			row.Text = ""
			row.Parent = box
			local limit = Instance.new("UITextSizeConstraint")
			limit.MaxTextSize = TEXT
			limit.Parent = row
			rows[index] = row
		end)
		-- Pass 33 round 19: guard the whole row cleanup branch inside pcall.
		pcall(function()
			if not okRow then rows[index] = nil end
		end)
	end

	-- the one shared close button, 100 x 26, top right, 6 px inside
	-- Pass 29 round 03: guard building the shared close button inside pcall.
	-- Pass 37 round 03: guard the shared close button build and z-order write inside pcall.
	local okCloseMake, close = pcall(function()
		local close = CloseButton.make(box)
		close.ZIndex = 4
		return close
	end)
	if not okCloseMake then
		close = nil
	end
	if not close then
		local function fallbackClose()
			local close = nil
			local okClose = pcall(function()
				close = CloseButton.make(box)
				close.ZIndex = 4
			end)
			if not okClose then
				close = nil
			end
			return close
		end
		-- Pass 42 round 04: guard the fallback close button build inside pcall.
		pcall(function()
			close = fallbackClose()
		end)
	end
	-- Pass 50: the Close button does not flash grey and sinks its tap so it cannot double close.
	pcall(function()
		close.AutoButtonColor = false
	end)
	pcall(function()
		close.Active = true
	end)
	-- Pass 25 round 01: guard the close button connection inside pcall.
	pcall(function()
		close.Activated:Connect(TalkBox.hide)
	end)

	-- the "…" press: the last press of a conversation closes it
	-- Pass 28 round 20: guard the More button creation, styling and attachment inside pcall.
	-- Pass 37 round 04: guard creating, configuring and attaching the more button inside pcall.
	local okMore = pcall(function()
		more = Instance.new("TextButton")
		more.Name = "More"
		more.BackgroundTransparency = 1
		more.Font = FONT
		more.TextSize = TEXT
		more.TextColor3 = Color3.fromRGB(245, 241, 230)
		more.Text = "…"
		more.AnchorPoint = Vector2.new(1, 1)
		more.Position = UDim2.new(1, -6, 1, -6)
		more.Size = UDim2.fromOffset(44, 26)
		more.ZIndex = 4
		more.Parent = box
	end)
	if not okMore then
		more = nil
	end
	-- Pass 50: the More button does not flash grey and sinks its tap.
	pcall(function()
		more.AutoButtonColor = false
	end)
	pcall(function()
		more.Active = true
	end)
	-- Pass 46 round 05: a long conversation pages through its extra lines before the final close.
	pcall(function()
		more.Activated:Connect(function()
			local total = #shown + #moreLines
			if #moreLines > 0 and pageStart + MAX_LINES <= total then
				local nextStart = pageStart + MAX_LINES
				pageStart = nextStart
				local pageLines = {}
				for index = 1, MAX_LINES do
					local at = nextStart + index - 1
					local line = if at <= #shown then shown[at] else moreLines[at - #shown]
					if line then
						table.insert(pageLines, line)
					end
					pcall(function()
						rows[index].Text = line or ""
					end)
				end
				pcall(function()
					box:SetAttribute("TalkPage", math.floor((nextStart - 1) / MAX_LINES) + 1)
					box:SetAttribute("TalkPages", math.max(1, math.ceil(total / MAX_LINES)))
					box:SetAttribute("TalkLines", #pageLines)
					box:SetAttribute("TalkText", table.concat(pageLines, " | "))
					hideAt = os.clock() + IDLE_SECONDS
				end)
				suppressNextHide = true
			end
		end)
	end)
	-- Pass 25 round 01: guard the more button connection inside pcall.
	pcall(function()
		more.Activated:Connect(TalkBox.hide)
	end)
end

-- Pass 51: HudLayout.talkBox still measures the old fixed guideRect. Use the real guide panel for
-- the current viewport so the box never sits on the guide card or its hint at 320 px wide.
-- Pass 63 target 1: read the banner rect GuidanceHud publishes on its own GUI.
-- Pass 64 target 3: read the live rect only and ignore it when GuidanceHud says no banner is up.
local function publishedHintBanner()
	local okRect, hintRect = pcall(function()
		local ph = playerGui
		if not ph then
			ph = player:WaitForChild("PlayerGui", 1)
		end
		local guide = ph and ph:FindFirstChild("GuideHud")
		local active = guide and guide:GetAttribute("HintBannerActive")
		local x = guide and guide:GetAttribute("HintBannerX")
		local y = guide and guide:GetAttribute("HintBannerY")
		local w = guide and guide:GetAttribute("HintBannerW")
		local h = guide and guide:GetAttribute("HintBannerH")
		if active == true and type(x) == "number" and type(y) == "number" and type(w) == "number" and type(h) == "number" and w > 0 and h > 0 then
			return { x = x, y = y, w = w, h = h }
		end
		return nil
	end)
	if okRect and type(hintRect) == "table" then
		return hintRect
	end
	return nil
end
-- Pass 65 target 1: read the live travel wait line rect so the talk box never sits on it.
local function liveTravelLine()
	local okRect, lineRect = pcall(function()
		local ph = playerGui
		if not ph then
			ph = player:WaitForChild("PlayerGui", 1)
		end
		local lineGui = ph and ph:FindFirstChild("HG_TravelLine")
		if not lineGui or not lineGui:IsA("ScreenGui") or lineGui.Enabled == false then
			return nil
		end
		local label = lineGui:FindFirstChildWhichIsA("TextLabel", true)
		if not label or label.Visible == false or label.Parent == nil then
			return nil
		end
		-- Pass 66 target 1: an empty travel line is not visible and reserves no space.
		local text = label.Text
		if type(text) ~= "string" or string.match(text, "%S") == nil then
			return nil
		end
		local pos = label.AbsolutePosition
		local size = label.AbsoluteSize
		if not pos or not size then
			return nil
		end
		local x, y, w, h = pos.X, pos.Y, size.X, size.Y
		if type(x) ~= "number" or type(y) ~= "number" or type(w) ~= "number" or type(h) ~= "number" then
			return nil
		end
		if x ~= x or y ~= y or w ~= w or h ~= h or math.abs(x) == math.huge or math.abs(y) == math.huge or math.abs(w) == math.huge or math.abs(h) == math.huge then
			return nil
		end
		if w <= 0 or h <= 0 then
			return nil
		end
		return { x = x, y = y, w = w, h = h }
	end)
	if okRect and type(lineRect) == "table" then
		return lineRect
	end
	return nil
end
-- Pass 66 target 2: read the live Deep Well prompt button so the talk box never sits on it.
local function liveDeepWellPrompt()
	local okRect, wellRect = pcall(function()
		local ph = playerGui
		if not ph then
			ph = player:WaitForChild("PlayerGui", 1)
		end
		local promptGui = ph and ph:FindFirstChild("HG_DeepWellPrompt")
		if not promptGui or not promptGui:IsA("ScreenGui") or promptGui.Enabled == false then
			return nil
		end
		local button = promptGui:FindFirstChild("DeepWellPromptButton")
		if not button or button.Visible == false or button.Parent == nil then
			return nil
		end
		local pos = button.AbsolutePosition
		local size = button.AbsoluteSize
		if not pos or not size then
			return nil
		end
		local x, y, w, h = pos.X, pos.Y, size.X, size.Y
		if type(x) ~= "number" or type(y) ~= "number" or type(w) ~= "number" or type(h) ~= "number" then
			return nil
		end
		if x ~= x or y ~= y or w ~= w or h ~= h or math.abs(x) == math.huge or math.abs(y) == math.huge or math.abs(w) == math.huge or math.abs(h) == math.huge then
			return nil
		end
		if w <= 0 or h <= 0 then
			return nil
		end
		return { x = x, y = y, w = w, h = h }
	end)
	if okRect and type(wellRect) == "table" then
		return wellRect
	end
	return nil
end
local function fitTalkBox(vp, r)
	local okGuide, guide = pcall(function()
		return HudLayout.guidePanel(vp)
	end)
	if not okGuide or type(guide) ~= "table" then
		return r
	end
	-- Pass 63 target 1: the Guidance hint banner rect is published by GuidanceHud.
	local hintBanner = publishedHintBanner()
	local bannerHit = type(hintBanner) == "table" and HudLayout.crosses(r, hintBanner)
	-- Pass 65 target 1: also read the live travel wait line and keep the talk box clear of it.
	local travelLine = liveTravelLine()
	local travelHit = type(travelLine) == "table" and HudLayout.crosses(r, travelLine)
	-- Pass 66 target 2: the live Deep Well prompt is the fourth widget on a small phone.
	local wellPrompt = liveDeepWellPrompt()
	local wellHit = type(wellPrompt) == "table" and HudLayout.crosses(r, wellPrompt)
	bannerHit = bannerHit or travelHit or wellHit
	if not HudLayout.crosses(r, guide) then
		if not bannerHit then
			return r
		end
	end
	local okChrome, top, banner, hint = pcall(function()
		return HudLayout.topBar(vp), HudLayout.banner(vp), HudLayout.hint(vp)
	end)
	local okBar, bar = pcall(function()
		return HudLayout.bottomBar(vp).row
	end)
	local candidates = {
		{ x = r.x, y = guide.y - HudLayout.TALK_GAP - r.h, w = r.w, h = r.h },
		{ x = r.x, y = guide.y + guide.h + HudLayout.TALK_GAP, w = r.w, h = r.h },
	}
	-- Pass 63 target 1: also try clear bands under and above the published hint banner.
	if type(hintBanner) == "table" then
		table.insert(candidates, { x = r.x, y = hintBanner.y + hintBanner.h + HudLayout.TALK_GAP, w = r.w, h = r.h })
		table.insert(candidates, { x = r.x, y = hintBanner.y - HudLayout.TALK_GAP - r.h, w = r.w, h = r.h })
	end
	-- Pass 65 target 1: also try clear bands under and above the live travel wait line.
	if type(travelLine) == "table" then
		table.insert(candidates, { x = r.x, y = travelLine.y - HudLayout.TALK_GAP - r.h, w = r.w, h = r.h })
		table.insert(candidates, { x = r.x, y = travelLine.y + travelLine.h + HudLayout.TALK_GAP, w = r.w, h = r.h })
	end
	-- Pass 66 target 2: also try clear bands under and above the live Deep Well prompt.
	if type(wellPrompt) == "table" then
		table.insert(candidates, { x = r.x, y = wellPrompt.y - HudLayout.TALK_GAP - r.h, w = r.w, h = r.h })
		table.insert(candidates, { x = r.x, y = wellPrompt.y + wellPrompt.h + HudLayout.TALK_GAP, w = r.w, h = r.h })
	end
	for _, c in ipairs(candidates) do
		local inside = c.x >= HudLayout.TALK_MARGIN and c.y >= HudLayout.TALK_MARGIN
			and c.x + c.w <= vp.w - HudLayout.TALK_MARGIN and c.y + c.h <= vp.h - HudLayout.TALK_MARGIN
		local clear = not HudLayout.crosses(c, guide)
		if okChrome and type(top) == "table" then
			clear = clear and not HudLayout.crosses(c, top)
		end
		if okChrome and type(banner) == "table" then
			clear = clear and not HudLayout.crosses(c, banner)
		end
		if okChrome and type(hint) == "table" then
			clear = clear and not HudLayout.crosses(c, hint)
		end
		if type(hintBanner) == "table" then
			clear = clear and not HudLayout.crosses(c, hintBanner)
		end
		if type(travelLine) == "table" then
			clear = clear and not HudLayout.crosses(c, travelLine)
		end
		if type(wellPrompt) == "table" then
			clear = clear and not HudLayout.crosses(c, wellPrompt)
		end
		if okBar and type(bar) == "table" then
			clear = clear and not HudLayout.crosses(c, bar)
		end
		if inside and clear then
			return c
		end
	end
	return nil
end

local function place()
	if not box then
		return
	end
	-- Pass 39 round 03: guard the viewport read inside pcall.
	local okVp, vp = pcall(viewport)
	if not okVp then
		return
	end
	-- Pass 22 round 05: guard the layout rect read and box placement.
	local okRect, r = pcall(function()
		return HudLayout.talkBox(vp)
	end)
	if not okRect or type(r) ~= "table" then
		return
	end
	local okFit, fitted = pcall(function()
		return fitTalkBox(vp, r)
	end)
	if okFit then
		if fitted == nil then
			pcall(function()
				box.Visible = false
			end)
			return
		end
		if type(fitted) == "table" then
			r = fitted
		end
	end
	pcall(function()
		box.Position = UDim2.fromOffset(r.x, r.y)
		box.Size = UDim2.fromOffset(r.w, r.h)
		box:SetAttribute("TalkRect", string.format("%d,%d,%d,%d", r.x, r.y, r.w, r.h))
	end)
end

-- Pass 48: tell the server a talk ended even when the client never showed the box, so the
-- speaker drops its hold and a walker resumes instead of waiting out the hold timeout.
local function closeServerTalk()
	pcall(function()
		if remote and type(remote.FireServer) == "function" then
			remote:FireServer("closed")
		end
	end)
end

-- Show up to three short lines from one person. No lines means the conversation is over.
function TalkBox.say(name, lines)
	if not box then
		return
	end
	if type(lines) ~= "table" or #lines == 0 then
		quietClose = true
		-- Pass 38 round 16: guard the empty lines hide call inside pcall.
		pcall(function()
			TalkBox.hide()
		end)
		quietClose = false
		return
	end
	-- Pass 48: collection, gear, another talk overlay, reveal or card detail already owns the
	-- screen. Refuse the lines before showing anything and close the server-side talk.
	local okBlocked, blocked = pcall(function()
		return blockedByPanel ~= nil and blockedByPanel()
	end)
	if okBlocked and blocked then
		quietClose = true
		pcall(function()
			TalkBox.hide()
		end)
		quietClose = false
		closeServerTalk()
		return
	end
	shown = {}
	moreLines = {}
	pageStart = 1
	suppressNextHide = false
	local seenLine = {}
	local scan = math.min(#lines, MAX_SCAN)
	-- Pass 50: the client scan cap matches the 24-line server paging cap.
	scan = math.min(scan, MAX_TOTAL_LINES)
	for index = 1, scan do
		if type(lines[index]) == "string" then
			-- Pass 29 round 04: guard short(line) inside pcall; a failed line is skipped.
			local okLine, line = pcall(function()
				return short(lines[index])
			end)
			if not okLine or type(line) ~= "string" then
				line = ""
			end
			if line ~= "" and not seenLine[line] then
				if #shown >= MAX_LINES then
					-- Pass 46 round 05: keep lines beyond the first page for the More button.
					pcall(function()
						seenLine[line] = true
						moreLines[#moreLines + 1] = line
					end)
				else
					-- Pass 41 round 04: guard the seen line and shown insert inside pcall.
					pcall(function()
						seenLine[line] = true
						shown[#shown + 1] = line
					end)
				end
			end
		end
	end
	if #shown == 0 then
		quietClose = true
		-- Pass 38 round 17: guard the empty shown hide call inside pcall.
		pcall(function()
			TalkBox.hide()
		end)
		quietClose = false
		return
	end
	for index = 1, MAX_LINES do
		-- Pass 19 round 17: guard the row text write inside pcall.
		pcall(function()
			rows[index].Text = shown[index] or ""
		end)
	end
	-- Pass 49: the page count matches the real pages behind the More button.
	local pages = math.max(1, math.ceil((#shown + #moreLines) / MAX_LINES))
	-- Pass 50: publish page attributes before the box shows so no frame has a stale page.
	pcall(function()
		box:SetAttribute("TalkPage", 1)
	end)
	pcall(function()
		box:SetAttribute("TalkPages", pages)
	end)
	local shownName = ""
	if type(name) == "string" then
		-- Pass 29 round 05: guard shortName(name) inside pcall.
		local okShort, shorted = pcall(function()
			shownName = shortName(name)
		end)
		if not okShort or type(shownName) ~= "string" then
			shownName = ""
		end
	end
	if shownName == "" then
		shownName = "Villager"
	end
	-- Pass 22 round 06: guard the display-name layout call and fall back to the shown name.
	local okWho = pcall(function()
		who.Text = string.upper(HudLayout.displayName(shownName))
	end)
	if not okWho then
		pcall(function()
			who.Text = string.upper(shownName)
		end)
	end
	-- Pass 35 round 17: guard the say place call inside pcall.
	pcall(function()
		place()
	end)
	-- Pass 23 round 03: guard showing the box and catcher on a malformed UI.
	pcall(function()
		box.Visible = true
	end)
	pcall(function()
		catcher.Visible = true
	end)
	-- Pass 39 round 04: guard the idle timer clock read inside pcall.
	local okIdle, nowIdle = pcall(function()
		return os.clock() + IDLE_SECONDS
	end)
	if okIdle and type(nowIdle) == "number" then
		hideAt = nowIdle
	else
		hideAt = 0
	end
	-- Pass 61 target 2: opening a talk while riding keeps the ride signals unchanged.
	local rideBeforeTalk = captureRideState()
	-- Pass 36 round 17: guard the stopWalk call inside pcall.
	pcall(function()
		stopWalk()
	end)
	restoreRideState(rideBeforeTalk)
	-- Pass 62 target 3: keep the pre-bump snapshot for the whole open talk.
	if talkRideSnap == nil then
		talkRideSnap = rideBeforeTalk
	end
	-- Pass 46 round 04: remember where the player stood when the talk opened.
	local okAnchor, anchorPos = pcall(function()
		local ch = player.Character
		local hrp = ch and ch:FindFirstChild("HumanoidRootPart")
		return hrp and hrp.Position
	end)
	if okAnchor and anchorPos then
		talkAnchor = anchorPos
	else
		talkAnchor = nil
	end
	-- Pass 24 round 02: guard the talk box attribute writes inside pcall.
	pcall(function()
		box:SetAttribute("TalkOpen", true)
		box:SetAttribute("TalkLines", #shown)
		box:SetAttribute("TalkWho", who.Text)
		box:SetAttribute("TalkSpeaker", shownName)
		box:SetAttribute("TalkText", table.concat(shown, " | "))
	end)
end

build()
place()

-- Pass 27 round 01: guard the Escape input connection inside pcall.
local okInput = pcall(function()
	UserInputService.InputBegan:Connect(function(input, processed)
		if processed then
			return
		end
		-- Pass 24 round 03: guard the Escape handler box.Visible read inside pcall.
		local okEscape, escapeVisible = pcall(function()
			return input.KeyCode == Enum.KeyCode.Escape and box and box.Visible
		end)
		if okEscape and escapeVisible then
			TalkBox.hide()
		end
	end)
end)

-- The bag, the gems page and the shop all take the screen; when one opens the box gives way, which is what
-- the bag key does when a player presses it while talking.
-- Pass 45 round 05: include the gear panel so the talk box closes over it.
local panels = { "HG_Bag", "HG_Gems", "HG_Shop", "GearGui" }

local function tallEnough(gui): boolean
	if not gui then
		return false
	end
	-- Pass 14 round 12: read a GuiObject height inside pcall before comparing it.
	local okSize, sy = pcall(function()
		return gui.AbsoluteSize.Y
	end)
	return okSize and type(sy) == "number" and sy == sy and math.abs(sy) ~= math.huge and sy > 200
end

local function panelOpen(): boolean
	-- Pass 22 round 03: guard the EdgeMenu attribute read inside pcall and keep the old pin line.
	local edge = nil
	local okEdge, edgeValue = pcall(function()
		local edge = playerGui:GetAttribute("EdgeMenu")
		return edge
	end)
	if okEdge then
		edge = edgeValue
	end
	if type(edge) == "string" and edge ~= "" then
		return true
	end
	-- Pass 24 round 04: guard the SnipeHud lookup inside pcall.
	local okSnipe, snipe = pcall(function()
		local snipe = playerGui:FindFirstChild("SnipeHud")
		return snipe
	end)
	if not okSnipe then
		snipe = nil
	end
	if snipe then
		for _, name in ipairs({ "HG_Guidebook", "HG_Gemkin", "HG_Settings" }) do
			-- Pass 19 round 16: guard the snipe frame lookup inside pcall.
			local okFind, frame = pcall(function()
				return snipe:FindFirstChild(name, true)
			end)
			if okFind and frame then
				-- Pass 16 round 11: guard the snipe frame IsA inside pcall.
				local okFrame, isFrame = pcall(function()
					return frame:IsA("GuiObject")
				end)
				-- Pass 25 round 03: guard the snipe frame Visible read inside pcall.
				local okVisible, visible = pcall(function()
					if okFrame and isFrame and frame.Visible and tallEnough(frame) then
						return true
					end
					return false
				end)
				if okVisible and visible then
					return true
				end
			end
		end
	end
	for _, name in ipairs(panels) do
		-- Pass 24 round 04: guard the panel FindFirstChild lookup inside pcall.
		local okGuiFind, gui = pcall(function()
			local gui = playerGui:FindFirstChild(name)
			return gui
		end)
		if not okGuiFind then
			gui = nil
		end
		-- Pass 16 round 12: guard the panel Gui IsA inside pcall.
		local okGui, isGui = pcall(function()
			return gui:IsA("ScreenGui")
		end)
		if okGui and isGui then
			-- Pass 45 round 06: a disabled ScreenGui with a visible child is not an open panel.
			local okEnabled, enabled = pcall(function()
				return gui.Enabled
			end)
			if not okEnabled or enabled ~= false then
			-- Pass 22 round 04: guard the panel descendant scan inside pcall.
			local okPanel, open = pcall(function()
				for _, child in ipairs(gui:GetDescendants()) do
					-- Pass 17 round 11: guard the panel child IsA check inside pcall.
					local okChild, isChild = pcall(function()
						return child:IsA("GuiObject")
					end)
					-- Pass 25 round 04: guard the panel child Visible read inside pcall.
					local okVisible, visible = pcall(function()
						if okChild and isChild and child.Visible and tallEnough(child) then
							return true
						end
						return false
					end)
					if okVisible and visible then
						return true
					end
				end
				return false
			end)
			if okPanel and open then
				return true
			end
			end
		end
	end
	-- Pass 46 round 01: an open card reveal overlay is a panel too.
	local okReveal, revealOpen = pcall(function()
		local flag = playerGui:GetAttribute("HG_RevealCardOpen")
		return flag == true or flag == "true"
	end)
	if okReveal and revealOpen then
		return true
	end
	-- Pass 46 round 02: the ultimate cinema card also takes the screen.
	local okCinema, cinemaOpen = pcall(function()
		local flag = player:GetAttribute("HG_CinemaPlaying")
		return flag == true or flag == "true"
	end)
	if okCinema and cinemaOpen then
		return true
	end
	-- Pass 48: the card collection binder and its card detail overlay are panels too.
	local okCards, cardsOpen = pcall(function()
		local cards = playerGui:FindFirstChild("GirlCards")
		if not (cards and cards:IsA("ScreenGui")) then
			return false
		end
		local okEnabled, enabled = pcall(function()
			return cards.Enabled
		end)
		if okEnabled and enabled == false then
			return false
		end
		local page = cards:FindFirstChild("Collection", true)
		if not (page and page:IsA("GuiObject") and page.Visible) then
			return false
		end
		if tallEnough(page) then
			return true
		end
		local detail = cards:FindFirstChild("Card detail", true)
		return detail ~= nil and detail:IsA("GuiObject") and detail.Visible == true
	end)
	if okCards and cardsOpen then
		return true
	end
	return false
end

blockedByPanel = panelOpen

-- Pass 57 targets 1 and 2: gate NPC talk prompts while a card/panel page owns the screen and
-- while another prompt wants the same key. A prompt that wants to appear waits, then shows
-- after the page closes. A destroyed or out-of-range prompt is dropped cleanly, never stuck.
local heldTalkPrompts = {}
local otherKeyPrompts = {}
local talkPromptGateBlocked = false
-- Pass 58 target 3: hold talk prompts briefly after another E prompt fires, so a held prompt
-- returns on the next press and never catches the same press.
local OTHER_KEY_COOLDOWN_SECONDS = 0.15
local otherKeyTriggeredAt = 0
-- Pass 59 target 2: keep the second quick press on key or touch and apply it after the cooldown.
local PENDING_TALK_PRESS_SECONDS = OTHER_KEY_COOLDOWN_SECONDS + 0.35
local pendingTalkPressAt = 0
-- Pass 62 target 1: while E or touch is held, a talk prompt opens once and stays off until release.
local talkInputDown = false
local heldForRelease = {}
-- Pass 66 target 4: a held prompt that stays away for 30 seconds expires clean.
local TALK_PROMPT_AWAY_SECONDS = 30
local talkPromptAway = {}
local function isTalkHoldInput(inputType, keyCode): boolean
	local isKey = keyCode == Enum.KeyCode.E
	local isTouch = inputType == Enum.UserInputType.Touch or inputType == Enum.UserInputType.MouseButton1
	return isKey or isTouch
end
-- Pass 58 target 2: a held prompt only comes back when the player is still in range.
local PROMPT_RANGE_MARGIN = 0.75

local function otherKeyCooling(): boolean
	local ok, cooling = pcall(function()
		return otherKeyTriggeredAt > 0 and (os.clock() - otherKeyTriggeredAt) < OTHER_KEY_COOLDOWN_SECONDS
	end)
	return ok and cooling == true
end

local function rememberTalkPress(inputType, keyCode): boolean
	local ok, remembered = pcall(function()
		if not otherKeyCooling() then
			return false
		end
		local isKey = keyCode == Enum.KeyCode.E
		local isTouch = inputType == Enum.UserInputType.Touch or inputType == Enum.UserInputType.MouseButton1
		if not (isKey or isTouch) then
			return false
		end
		pendingTalkPressAt = os.clock()
		return true
	end)
	return ok and remembered == true
end

local function promptInRange(prompt): boolean
	local ok, inRange = pcall(function()
		if not prompt or typeof(prompt) ~= "Instance" or prompt.Parent == nil then
			return false
		end
		if not prompt:IsA("ProximityPrompt") then
			return false
		end
		local maxDist = prompt.MaxActivationDistance
		if type(maxDist) ~= "number" or maxDist ~= maxDist or maxDist <= 0 then
			maxDist = 10
		end
		local ch = player.Character
		local root = ch and ch:FindFirstChild("HumanoidRootPart")
		if not (root and root:IsA("BasePart")) then
			return false
		end
		local parent = prompt.Parent
		local pos = nil
		if parent and parent:IsA("BasePart") then
			pos = parent.Position
		elseif parent and parent:IsA("Attachment") then
			pos = parent.WorldPosition
		end
		if not pos then
			return false
		end
		local d = (pos - root.Position).Magnitude
			local storedBase = prompt.__talkEdgeBase
		if type(storedBase) == "number" and storedBase == storedBase and storedBase > 0 and math.abs(storedBase) ~= math.huge then
			maxDist = storedBase
		end
		-- Pass 60 target 3: enter at the radius edge and keep a small edge band so it cannot flicker.
		local wasInside = prompt.__talkRangeInside == true
		if d == d and d <= maxDist then
			prompt.__talkRangeInside = true
			return true
		end
		if wasInside then
			return d == d and d <= maxDist + PROMPT_RANGE_MARGIN
		end
		prompt.__talkRangeInside = false
		return false
	end)
	return ok and inRange == true
end

local function clearPromptAway(prompt)
	if prompt ~= nil then
		talkPromptAway[prompt] = nil
	end
end
local function markPromptAway(prompt)
	if prompt ~= nil and talkPromptAway[prompt] == nil then
		talkPromptAway[prompt] = os.clock()
	end
end
local function expireAwayPrompts()
	local now = os.clock()
	local expired = {}
	for prompt, since in pairs(talkPromptAway) do
		if type(since) == "number" and now - since >= TALK_PROMPT_AWAY_SECONDS then
			table.insert(expired, prompt)
		end
	end
	for _, prompt in ipairs(expired) do
		talkPromptAway[prompt] = nil
		heldForRelease[prompt] = nil
		heldTalkPrompts[prompt] = nil
		-- Pass 66 target 4: after a long absence the record expires clean. Re-enable a
		-- live prompt so no stuck hold remains; no ghost talk box is kept open.
		pcall(function()
			if prompt ~= nil and prompt.Parent ~= nil and prompt:IsA("ProximityPrompt") and prompt:IsDescendantOf(workspace) and prompt.Enabled == false then
				prompt.Enabled = true
			end
		end)
	end
end

local function restoreHeldForRelease()
	if talkInputDown then
		return
	end
	local restore = {}
	for prompt in pairs(heldForRelease) do
		table.insert(restore, prompt)
	end
	for _, prompt in ipairs(restore) do
		pcall(function()
			-- Pass 65 target 4: keep a held prompt recorded while its NPC is away so it
			-- comes back talkable on return; drop only gone prompts or ones already enabled.
			local valid = prompt ~= nil and prompt.Parent ~= nil and prompt:IsA("ProximityPrompt") and prompt:IsDescendantOf(workspace)
			if not valid or prompt.Enabled == true then heldForRelease[prompt] = nil return end
			if valid and promptInRange(prompt) and not talkPromptGateBlocked and not otherKeyCooling() and prompt.Enabled == false then prompt.Enabled = true heldForRelease[prompt] = nil end
		end)
		if heldForRelease[prompt] ~= nil then
			pcall(function()
				-- Pass 66 target 4: start the 30 second away clock only while out of range.
				if prompt ~= nil and prompt.Parent ~= nil and prompt:IsA("ProximityPrompt") and prompt:IsDescendantOf(workspace) and not promptInRange(prompt) then
					markPromptAway(prompt)
				end
			end)
		else
			clearPromptAway(prompt)
		end
	end
end

-- Pass 61 target 1: live edge state machine keeps the prompt open through the 10.75 band.
local talkPromptEdges = {}
local talkPromptShows = 0
local talkPromptClears = 0
local function promptEdgeBase(prompt): number
	local ok, base = pcall(function()
		local stored = prompt.__talkEdgeBase
		if type(stored) == "number" and stored == stored and stored > 0 and math.abs(stored) ~= math.huge then
			return stored
		end
		local maxDist = prompt.MaxActivationDistance
		if type(maxDist) ~= "number" or maxDist ~= maxDist or maxDist <= 0 or math.abs(maxDist) == math.huge then
			maxDist = 10
		end
		prompt.__talkEdgeBase = maxDist
		return maxDist
	end)
	return if ok and type(base) == "number" then base else 10
end
local function promptRawDistance(prompt)
	local ok, d = pcall(function()
		local ch = player.Character
		local root = ch and ch:FindFirstChild("HumanoidRootPart")
		if not (root and root:IsA("BasePart")) then
			return nil
		end
		local parent = prompt.Parent
		local pos = nil
		if parent and parent:IsA("BasePart") then
			pos = parent.Position
		elseif parent and parent:IsA("Attachment") then
			pos = parent.WorldPosition
		end
		if not pos then
			return nil
		end
		return (pos - root.Position).Magnitude
	end)
	return ok and d or nil
end
local function clearTalkPromptEdge(prompt)
	local ok = pcall(function()
		if prompt.__talkRangeInside == true or prompt.__talkEdgeOpen == true then
			talkPromptClears += 1
			workspace:SetAttribute("HG_TalkPromptClears", talkPromptClears)
		end
		prompt.__talkRangeInside = false
		prompt.__talkEdgeOpen = false
		local base = promptEdgeBase(prompt)
		if prompt.MaxActivationDistance ~= base then
			prompt.MaxActivationDistance = base
		end
	end)
	return ok
end
local function updateTalkPromptEdge(prompt): string
	local ok, state = pcall(function()
		if not prompt or typeof(prompt) ~= "Instance" or prompt.Parent == nil then
			return "gone"
		end
		if not prompt:IsA("ProximityPrompt") then
			return "gone"
		end
		local promptName = prompt.Name
		if promptName ~= "HG_TalkPrompt" and promptName ~= "TalkPrompt" then
			return "gone"
		end
		local d = promptRawDistance(prompt)
		if type(d) ~= "number" or d ~= d or math.abs(d) == math.huge then
			return "unknown"
		end
		local base = promptEdgeBase(prompt)
		local keep = base + PROMPT_RANGE_MARGIN
		if d <= base then
			if prompt.__talkRangeInside ~= true then
				prompt.__talkRangeInside = true
			end
			if prompt.__talkEdgeOpen ~= true then
				prompt.__talkEdgeOpen = true
				talkPromptShows += 1
				workspace:SetAttribute("HG_TalkPromptShows", talkPromptShows)
			end
			if prompt.MaxActivationDistance ~= keep then
				prompt.MaxActivationDistance = keep
			end
			talkPromptEdges[prompt] = true
			return "inside"
		elseif prompt.__talkRangeInside == true and d <= keep then
			if prompt.MaxActivationDistance ~= keep then
				prompt.MaxActivationDistance = keep
			end
			talkPromptEdges[prompt] = true
			return "band"
		end
		if prompt.__talkRangeInside == true or prompt.__talkEdgeOpen == true then
			clearTalkPromptEdge(prompt)
		else
			local resetBase = promptEdgeBase(prompt)
			if prompt.MaxActivationDistance ~= resetBase then
				prompt.MaxActivationDistance = resetBase
			end
			prompt.__talkEdgeOpen = false
		end
		return "outside"
	end)
	return if ok and type(state) == "string" then state else "unknown"
end

local function applyPendingTalkPress(prompt): boolean
	if pendingTalkPressAt <= 0 then
		return false
	end
	local ok, applied = pcall(function()
		if os.clock() - pendingTalkPressAt > PENDING_TALK_PRESS_SECONDS then
			pendingTalkPressAt = 0
			return false
		end
		if not prompt or prompt.Parent == nil or prompt.Enabled ~= true or not promptInRange(prompt) then
			-- Pass 60 target 2: a press that walked out of range drops clean, never fires late.
			pendingTalkPressAt = 0
			return false
		end
		pendingTalkPressAt = 0
		prompt:InputHoldBegin()
		prompt:InputHoldEnd()
		return true
	end)
	return ok and applied == true
end

local function isTalkPrompt(prompt): boolean
	local ok, matched = pcall(function()
		if not prompt or typeof(prompt) ~= "Instance" then
			return false
		end
		if not prompt:IsA("ProximityPrompt") then
			return false
		end
		local name = prompt.Name
		return name == "HG_TalkPrompt" or name == "TalkPrompt"
	end)
	return ok and matched == true
end

local function sharesTalkKey(prompt): boolean
	local ok, shares = pcall(function()
		if not prompt or typeof(prompt) ~= "Instance" then
			return false
		end
		if not prompt:IsA("ProximityPrompt") then
			return false
		end
		if isTalkPrompt(prompt) then
			return false
		end
		return prompt.KeyboardKeyCode == Enum.KeyCode.E
	end)
	return ok and shares == true
end

local function holdTalkPrompt(prompt)
	local ok, held = pcall(function()
		if not isTalkPrompt(prompt) then
			return false
		end
		if prompt.Enabled == true then
			prompt.Enabled = false
			return true
		end
		return false
	end)
	if ok and held then
		heldTalkPrompts[prompt] = true
	end
end

local function refreshTalkPrompts()
	-- Pass 66 target 4: expire a held prompt after 30 seconds away before refreshing.
	pcall(function()
		expireAwayPrompts()
	end)
	local blocked = false
	local okPanel, open = pcall(function()
		return panelOpen()
	end)
	if okPanel and open then
		blocked = true
	end
	if not blocked then
		for prompt in pairs(otherKeyPrompts) do
			local okAlive, alive = pcall(function()
				return prompt ~= nil and prompt.Parent ~= nil and prompt:IsA("ProximityPrompt") and prompt:IsDescendantOf(workspace) and prompt.Enabled ~= false
			end)
			if okAlive and alive then
				blocked = true
			else
				otherKeyPrompts[prompt] = nil
			end
		end
	end
	if not blocked and otherKeyCooling() then
		blocked = true
	end
	if blocked then
		if not talkPromptGateBlocked then
			local okItems, items = pcall(function()
				return workspace:GetDescendants()
			end)
			if okItems and type(items) == "table" then
				for _, item in ipairs(items) do
					local okIs, isPrompt = pcall(function()
						return item:IsA("ProximityPrompt")
					end)
					if okIs and isPrompt and isTalkPrompt(item) then
						holdTalkPrompt(item)
					end
				end
			end
		end
		talkPromptGateBlocked = true
		return
	end
	talkPromptGateBlocked = false
	local restoredPrompt = nil
	if next(heldTalkPrompts) ~= nil then
		local restore = {}
		for prompt in pairs(heldTalkPrompts) do
			table.insert(restore, prompt)
		end
		heldTalkPrompts = {}
		for _, prompt in ipairs(restore) do
			local okAlive, alive = pcall(function()
				return prompt ~= nil and prompt.Parent ~= nil and prompt:IsA("ProximityPrompt") and prompt:IsDescendantOf(workspace)
			end)
			if okAlive and alive and promptInRange(prompt) then
				if heldForRelease[prompt] and talkInputDown then
					-- Pass 62 target 1: keep the triggered prompt off while the key stays down.
					clearPromptAway(prompt)
					pcall(function()
						holdTalkPrompt(prompt)
					end)
				else
				local okEn, enabled = pcall(function()
					return prompt.Enabled
				end)
				if okEn and enabled == false then
					pcall(function()
						prompt.Enabled = true
					end)
					clearPromptAway(prompt)
					restoredPrompt = prompt
				end
				end
			elseif okAlive and alive then
				-- Pass 65 target 4: the NPC went away; keep the prompt held until it comes back.
				-- Pass 66 target 4: the away clock lets a long absence expire clean.
				heldTalkPrompts[prompt] = true
				markPromptAway(prompt)
			else
				clearPromptAway(prompt)
			end
		end
	end
	if restoredPrompt then
		applyPendingTalkPress(restoredPrompt)
	end
	-- Pass 60 target 2: no prompt came back in range, so drop the held press clean.
	if pendingTalkPressAt > 0 and restoredPrompt == nil and not otherKeyCooling() then
		pendingTalkPressAt = 0
	end
	-- Pass 62 target 1: once the key is up, the prompt can come back in range.
	if not talkInputDown then
		restoreHeldForRelease()
	end
end

local okPromptService, promptService = pcall(function()
	return game:GetService("ProximityPromptService")
end)
if okPromptService and promptService then
	pcall(function()
		promptService.PromptShown:Connect(function(prompt)
			if isTalkPrompt(prompt) then
				-- Pass 61 target 1: mark the single open and hold the edge band.
				updateTalkPromptEdge(prompt)
				if talkPromptGateBlocked or otherKeyCooling() then
					holdTalkPrompt(prompt)
				else
					refreshTalkPrompts()
				end
			elseif sharesTalkKey(prompt) then
				otherKeyPrompts[prompt] = true
				refreshTalkPrompts()
			end
		end)
	end)
	pcall(function()
		promptService.PromptHidden:Connect(function(prompt)
			if otherKeyPrompts[prompt] then
				otherKeyPrompts[prompt] = nil
				refreshTalkPrompts()
			elseif isTalkPrompt(prompt) then
				-- Pass 61 target 1: count one clear only when the prompt really left the band.
				local state = updateTalkPromptEdge(prompt)
				if state == "outside" or state == "gone" then
					talkPromptEdges[prompt] = nil
				end
			end
		end)
	end)
	pcall(function()
		promptService.PromptTriggered:Connect(function(prompt)
			if isTalkPrompt(prompt) then
				-- Pass 62 target 1: a talk prompt triggered under a held key waits for release.
				if talkInputDown then
					heldForRelease[prompt] = true
					holdTalkPrompt(prompt)
				end
			elseif sharesTalkKey(prompt) then
				-- Pass 58 target 3: one press fires one E prompt; the talk prompt comes back after.
				otherKeyTriggeredAt = os.clock()
				refreshTalkPrompts()
			end
		end)
	end)
end

-- Pass 59 target 4: death or respawn drops held prompts, stale cooldown and pending presses.
local function resetTalkPromptState()
	for prompt in pairs(heldTalkPrompts) do
		pcall(function()
			if prompt and prompt.Parent and prompt:IsA("ProximityPrompt") then
				prompt.Enabled = true
			end
		end)
	end
	heldTalkPrompts = {}
	otherKeyPrompts = {}
	talkPromptGateBlocked = false
	otherKeyTriggeredAt = 0
	pendingTalkPressAt = 0
	talkInputDown = false
	heldForRelease = {}
	talkPromptAway = {}
	for prompt in pairs(talkPromptEdges) do
		pcall(function()
			prompt.__talkRangeInside = false
			prompt.__talkEdgeOpen = false
			local base = promptEdgeBase(prompt)
			if prompt.MaxActivationDistance ~= base then
				prompt.MaxActivationDistance = base
			end
		end)
	end
	talkPromptEdges = {}
end

-- Pass 59 target 2: the same quick press is caught on the key path and the phone touch path.
local okTalkInput = pcall(function()
	UserInputService.InputBegan:Connect(function(input)
		local okType, inputType = pcall(function()
			return input.UserInputType
		end)
		local okKey, keyCode = pcall(function()
			return input.KeyCode
		end)
		if okType and okKey then
			rememberTalkPress(inputType, keyCode)
			-- Pass 62 target 1: track E and touch held down at a talk prompt.
			if isTalkHoldInput(inputType, keyCode) then
				talkInputDown = true
			end
		end
	end)
end)

-- Pass 62 target 1: releasing E or touch lets the talk prompt return without another loop.
local okTalkInputEnd = pcall(function()
	UserInputService.InputEnded:Connect(function(input)
		local okType, inputType = pcall(function()
			return input.UserInputType
		end)
		local okKey, keyCode = pcall(function()
			return input.KeyCode
		end)
		if okType and okKey and isTalkHoldInput(inputType, keyCode) then
			talkInputDown = false
			restoreHeldForRelease()
		end
	end)
end)

local function bindRemote(event)
	if not event or event == boundRemote then
		return
	end
	-- Pass 25 round 02: guard the old connection Disconnect check and call inside pcall.
	local okOld, canDisconnect = pcall(function()
		if boundConnection and type(boundConnection.Disconnect) == "function" then
			return true
		end
		return false
	end)
	if okOld and canDisconnect then
		pcall(function()
			boundConnection:Disconnect()
		end)
	end
	-- Pass 43 round 02: guard clearing the old bound connection inside pcall.
	pcall(function()
		boundConnection = nil
	end)
	-- Pass 43 round 03: guard recording the bound remote inside pcall.
	pcall(function()
		boundRemote = event
	end)
	-- Pass 12 round 13: guard the IsA check so a non-Instance event cannot error the bind.
	local okRemote, isRemote = pcall(function()
		return event:IsA("RemoteEvent")
	end)
	if okRemote and isRemote then
		-- Pass 13 round 7: only a validated RemoteEvent becomes the live talk remote.
		-- Pass 43 round 04: guard setting the live talk remote inside pcall.
		pcall(function()
			remote = event
		end)
		-- Pass 14 round 13: a bad OnClientEvent connect cannot error the bind.
		local okConnect, connection = pcall(function()
			return event.OnClientEvent:Connect(TalkBox.say)
		end)
		if okConnect then
			-- Pass 44 round 04: guard storing the bound connection inside pcall.
			pcall(function()
				boundConnection = connection
			end)
		end
	end
end

local function rectKey(rect)
	if type(rect) ~= "table" then
		return "none"
	end
	return string.format("%.2f,%.2f,%.2f,%.2f", rect.x, rect.y, rect.w, rect.h)
end

local lastBlockerKey = nil

local function watch()
	-- Pass 57 targets 1 and 2: run the prompt gate even while the talk box is closed.
	pcall(function()
		refreshTalkPrompts()
	end)
	-- Pass 61 target 1: update live prompt edges every frame for clean enter and clear.
	pcall(function()
		local activeEdges = {}
		for prompt in pairs(talkPromptEdges) do
			table.insert(activeEdges, prompt)
		end
		for _, prompt in ipairs(activeEdges) do
			local edgeState = updateTalkPromptEdge(prompt)
			if edgeState == "gone" or edgeState == "unknown" then
				talkPromptEdges[prompt] = nil
			end
		end
	end)
	-- Pass 66 targets 1 and 2: when the live travel line, banner or Deep Well prompt appears,
	-- hides or empties, re-place once so the box moves once and returns to its own place.
	pcall(function()
		local key = rectKey(publishedHintBanner()) .. "|" .. rectKey(liveTravelLine()) .. "|" .. rectKey(liveDeepWellPrompt())
		if lastBlockerKey == nil then
			lastBlockerKey = key
		elseif key ~= lastBlockerKey then
			lastBlockerKey = key
			if box ~= nil and box.Visible == true then
				place()
			end
		end
	end)
	-- Pass 22 round 07: guard the live remote lookup inside pcall.
	local okFind, live = pcall(function()
		local live = ReplicatedStorage:FindFirstChild("HG_Talk")
		return live
	end)
	if not okFind then
		live = nil
	end
	-- Pass 16 round 13: guard the live remote IsA inside pcall.
	local okLive, isLive = pcall(function()
		return live:IsA("RemoteEvent")
	end)
	if live and live ~= boundRemote and okLive and isLive then
		-- Pass 30 round 09: guard the bindRemote call inside pcall.
		pcall(function()
			bindRemote(live)
		end)
	end
	-- Pass 24 round 03: guard the watch box.Visible read inside pcall.
	local okOpen, open = pcall(function()
		return not box or not box.Visible
	end)
	if not okOpen or open then
		return
	end
	-- Pass 46 round 04: being moved far from where the talk started closes the box.
	local okMoved, moved = pcall(function()
		if not talkAnchor then
			return false
		end
		local ch = player.Character
		local hrp = ch and ch:FindFirstChild("HumanoidRootPart")
		if not hrp then
			return false
		end
		local pos = hrp.Position
		if pos == nil then
			return false
		end
		return (pos - talkAnchor).Magnitude > 10
	end)
	if okMoved and moved then
		forceHide = true
		pcall(function()
			TalkBox.hide()
		end)
		forceHide = false
		return
	end
	-- Pass 15 round 18: a corrupt hide timer cannot error the watch loop.
	if type(hideAt) ~= "number" or hideAt ~= hideAt or math.abs(hideAt) == math.huge then
		hideAt = 0
	end
	if os.clock() > hideAt then
		-- Pass 35 round 18: guard the timeout hide call inside pcall.
		pcall(function()
			TalkBox.hide()
		end)
		return
	end
	-- Pass 29 round 06: guard the panelOpen check inside pcall.
	local okPanel, panelShown = pcall(function()
		return panelOpen()
	end)
	if okPanel and panelShown then
		-- Pass 36 round 18: guard the panel open hide call inside pcall.
		pcall(function()
			TalkBox.hide()
		end)
		return
	end
	-- the walk stays stopped while the box is up, even if something else writes the humanoid
	-- Pass 34 round 18: guard the humanoid call inside pcall.
	local okHum, hum = pcall(humanoid)
	if not okHum then
		hum = nil
	end
	if savedHumanoid and savedHumanoid ~= hum then
		-- A new body owns its own walk speed; close the old life's talk instead of freezing the new rig.
		-- Pass 35 round 19: guard the humanoid change hide call inside pcall.
		pcall(function()
			TalkBox.hide()
		end)
		return
	end
	-- Pass 46 round 03: dying mid-dialog closes the talk box instead of freezing a dead body.
	local okDead, isDead = pcall(function()
		return hum ~= nil and type(hum.Health) == "number" and hum.Health <= 0
	end)
	if okDead and isDead then
		pcall(function()
			TalkBox.hide()
		end)
		return
	end
	-- Pass 56 target 3: leave the ride speed alone while riding; the talk box can stay up.
	local riding = ridingNow()
	if hum and not savedHumanoid and not riding then
		savedHumanoid = hum
		-- Pass 18 round 20: read the Humanoid WalkSpeed inside pcall.
		local okSpeed, speed = pcall(function()
			return hum.WalkSpeed
		end)
		if okSpeed and type(speed) == "number" and speed == speed and speed > 0 and speed ~= math.huge and speed ~= -math.huge then
			savedWalk = speed
		else
			savedWalk = FALLBACK_WALK
		end
	end
	-- Pass 18 round 20: write the stopped walk inside pcall, unless the player is riding.
	if hum and not riding then
		pcall(function()
			if hum.WalkSpeed ~= 0 then
				hum.WalkSpeed = 0
			end
		end)
	end
	-- Pass 21 round 19: re-place the open box when the viewport changes.
	-- Pass 34 round 19: guard the place call inside pcall.
	pcall(function()
		place()
	end)
	local vp = viewport()
	-- Pass 17 round 13: guard the layout calls inside pcall so corrupt layout data cannot error the watch loop.
	local okLayout, mine, bar, guide, bag = pcall(function()
		return HudLayout.talkBox(vp), HudLayout.bottomBar(vp).row, HudLayout.guideRect(), HudLayout.bagRect(vp, HudLayout.BAG_PANEL_H)
	end)
	if not okLayout then
		return
	end
	local okGuide, card = pcall(function()
		return HudLayout.guidePanel(vp)
	end)
	if okGuide and type(card) == "table" then
		guide = card
	end
	local okFit, fitted = pcall(function()
		return fitTalkBox(vp, mine)
	end)
	if okFit and type(fitted) == "table" then
		mine = fitted
	end
	local okClear, clear = pcall(function()
		return not (HudLayout.crosses(mine, bar) or HudLayout.crosses(mine, guide) or HudLayout.crosses(mine, bag))
	end)
	if okClear then
		-- Pass 23 round 06: guard the TalkClear attribute write inside pcall.
		pcall(function()
			box:SetAttribute("TalkClear", clear)
		end)
	end
	if okClear and not clear then
		-- Pass 51: never keep an open box on top of the guide card when the screen changes.
		pcall(function()
			TalkBox.hide()
		end)
		return
	end
end

-- Pass 26 round 01: guard the HG_Talk remote wait inside pcall.
local okWait = pcall(function()
	remote = ReplicatedStorage:WaitForChild("HG_Talk", 30)
end)
if not okWait then
	remote = nil
end
-- Pass 36 round 19: guard the startup bindRemote call inside pcall.
pcall(function()
	bindRemote(remote)
end)

-- Pass 26 round 02: guard the CharacterRemoving connection inside pcall.
local okRemoving = pcall(function()
	return player.CharacterRemoving:Connect(function()
	-- The saved speed belongs to the old body; never carry it across a respawn.
	savedWalk = nil
	savedHumanoid = nil
	-- Pass 59 target 4: drop held talk prompts and stale E state on death and respawn.
	resetTalkPromptState()
	-- Pass 24 round 03: guard the CharacterRemoving box.Visible read inside pcall.
	local okVisible, visible = pcall(function()
		if box and box.Visible then
			return true
		end
		return false
	end)
	if okVisible and visible then
		TalkBox.hide()
	end
end)
end)
-- Pass 59 target 4: a fresh respawn also starts with no held prompt or cooldown from the old life.
pcall(function()
	return player.CharacterAdded:Connect(function()
		resetTalkPromptState()
	end)
end)

-- Pass 26 round 02: guard the Heartbeat watch connection inside pcall.
local okHeartbeat = pcall(function()
	game:GetService("RunService").Heartbeat:Connect(watch)
end)

-- Pass 36 round 20: guard the HG_TalkAt attribute write inside pcall.
pcall(function()
	player:SetAttribute("HG_TalkAt", os.clock())
end)
-- Pass 34 round 20: guard the ready log print inside pcall.
pcall(function()
	print(string.format("[TalkBox] ready: %d short lines of %d letters at most, %d px text, one shared close",
		MAX_LINES, MAX_LINE, TEXT))
end)
return TalkBox

