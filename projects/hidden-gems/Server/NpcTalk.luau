--!nonstrict
-- ServerScriptService/BetaServer/NpcTalk
-- NPC pass 1: one voice for the people of Wellmouth, in short lines.
--
-- Every person is a stock R6 model from People.luau (Person_<role>). The card-only Deep Well
-- girls (Girl_ models in DeepWellGirls) are hidden card models and get no talk prompt. This
-- module adds one generic Villager prompt per townsperson and one remote, and nothing else.
--
-- The prompt never shows the name. The name is revealed in TalkBox only after the player presses
-- Talk. Manual close sends "closed" so the next press opens fresh lines. Each townsperson speaks
-- their own TownFolk line (PersonLine attribute), with a short role line as fallback.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local NpcTalk = {}

NpcTalk.REMOTE = "HG_Talk"
NpcTalk.REACH = 10
NpcTalk.MAX_LINES = 3
NpcTalk.MAX_TOTAL = 24
NpcTalk.MAX_LINE = 46
NpcTalk.SECOND_PRESS = 12
NpcTalk.DOUBLE_EVENT = 0.35
NpcTalk.HOLD_SECONDS = 25
NpcTalk.RANGE_MARGIN = 0.75
NpcTalk.PROMPT = "Villager"
NpcTalk.dressed = 0

NpcTalk.LINES = {
-- Pass 20 round 12: every fallback role has a full three-line exchange, each line at most 46 letters.
	smith = { "Iron wants a slow hand.", "Rush and you lose the edge.", "Bring me a core and I will show you." },
	shopkeeper = { "Good gear costs good Shards.", "Bring EXP and we will talk.", "Shards first. Then the good gear." },
	queue = { "We wait our turn.", "The board calls us when it is ready.", "No one jumps the line in Wellmouth." },
	well_keeper = { "The well is deep.", "The water is cold. Do not lean too far.", "Shards open the well. Lumen is its gift." },
	sweeper = { "Dust everywhere.", "It hides the shine in the seams.", "Somebody must keep it clean." },
	sitter = { "Sit a while.", "The sun on these stones is worth it.", "The Deep Well can wait." },
	walker = { "I walk the ring twice a day.", "It keeps my knees honest.", "The ring is the heart of Wellmouth." },
	miner = { "Every seam has a grain.", "Find it and the core comes free.", "The dark ones fight back." },
	fighter = { "Guard your back in the dark.", "The bats do not ask first.", "Nothing climbs past me without a word." },
}

NpcTalk.DEFAULT = { "Morning.", "Mind the seams on the way down.", "The well keeps its own counsel." }

local ROLE_ORDER = { "smith", "shopkeeper", "queue", "well_keeper", "sweeper", "sitter", "walker", "miner", "fighter" }

-- Fault 2 (Studio Play): proper display names for the nine TownFolk, keyed by PersonId. Used only
-- when a saved or legacy model is missing its PersonName attribute, so the talk header shows
-- "Pip" and not the raw model name "Person_sweeper".
NpcTalk.NAMES = {
	shopkeeper = "Marlow",
	queue_one = "Ida",
	queue_two = "Nell",
	well_keeper = "Sedge",
	smith = "Bram",
	walker_one = "Toby",
	walker_two = "Rowe",
	sweeper = "Pip",
	sitter = "Ottilie",
}

NpcTalk.CLICK = "HG_TalkClick"

local function trim(value: string): string
	local one = string.gsub(value, "%s+", " ")
	-- Pass 40 round 05: guard the whitespace trims inside pcall.
	pcall(function()
		one = string.gsub(one, "^%s+", "")
		one = string.gsub(one, "%s+$", "")
	end)
	return one
end

local function safeCount(value: any): number
	if type(value) ~= "number" or value ~= value or math.abs(value) == math.huge or value < 0 then
		return 0
	end
	return math.floor(value)
end

local function lineTooLong(text: string, limit: number): boolean
	local n = utf8.len(text)
	if n == nil then
		return #text > limit
	end
	return n > limit
end

local function clipLineChars(text: string, limit: number): string
	local n = utf8.len(text)
	if n == nil or n <= limit then
		return text
	end
	local stop = utf8.offset(text, limit + 1)
	if not stop then
		return text
	end
	return string.sub(text, 1, stop - 1)
end

local function clipLine(value: any): string
	local line = trim(tostring(value or ""))
	if lineTooLong(line, NpcTalk.MAX_LINE) then
		local cut = clipLineChars(line, NpcTalk.MAX_LINE - 1)
		local space = string.match(cut, "^(.*)%s")
		if space and space ~= "" then
			cut = space
		end
		-- Pass 40 round 06: guard the cut punctuation cleanup inside pcall.
		pcall(function()
			cut = string.gsub(cut, "[,;:]+$", "")
		end)
		if cut == "" then
			line = ""
		elseif string.match(cut, "[%.%!%?]$") then
			line = cut
		else
			-- Pass 44 round 05: guard appending the clip period suffix inside pcall.
			pcall(function()
				line = cut .. "."
			end)
		end
	end
	if not lineTooLong(line, NpcTalk.MAX_LINE) then
		local tail = string.gsub(line, "[,;:]+$", "")
		if tail ~= line then
			-- Pass 12 round 10: trim spaces left before the stripped punctuation before adding a period.
			-- Pass 41 round 05: guard the tail trim inside pcall.
			pcall(function()
				line = string.gsub(tail, "%s+$", "")
			end)
			if line ~= "" then
				if not string.match(line, "[%.%!%?]$") then
					-- Pass 42 round 05: guard the clipped line period suffix inside pcall.
					pcall(function()
						line = line .. "."
					end)
				end
			end
		end
	end
	return line
end

local function customLinesFor(model): { string }?
	-- Pass 24 round 08: guard the PersonLine attribute read inside pcall.
	local okLine, raw = pcall(function()
		local raw = model:GetAttribute("PersonLine")
		return raw
	end)
	if not okLine then
		raw = nil
	end
	if type(raw) ~= "string" then
		return nil
	end
	local out = {}
	local seenLine = {}
	-- Pass 32 round 17: guard the lines string.gmatch inside pcall.
	local okGmatch, iter = pcall(function()
		return string.gmatch(raw, "([^/]+)")
	end)
	if not okGmatch or not iter then
		return nil
	end
	for piece in iter do
		local line = clipLine(piece)
		if line ~= "" and not seenLine[line] then
			-- Pass 40 round 08: guard the seen line mark inside pcall.
			pcall(function()
				seenLine[line] = true
			end)
			-- Pass 39 round 06: guard the custom line insert inside pcall.
			pcall(function()
				table.insert(out, line)
			end)
			if #out >= NpcTalk.MAX_TOTAL then
				break
			end
		end
	end
	if #out == 0 then
		return nil
	end
	return out
end

-- The lines for a person. Own PersonLine text wins; otherwise the first role word picks lines.
function NpcTalk.linesFor(name: string, model: any?): { string }
	if model then
		local ok, custom = pcall(customLinesFor, model)
		if ok and custom then
			return custom
		end
	end
	-- Pass 33 round 13: guard the name lower conversion inside pcall.
	local okLower, lower = pcall(function()
		return string.lower(tostring(name or ""))
	end)
	if not okLower or type(lower) ~= "string" then
		lower = ""
	end
	local chosen = NpcTalk.DEFAULT
	for _, role in ipairs(ROLE_ORDER) do
		if string.find(lower, role, 1, true) then
			local lines = NpcTalk.LINES[role]
			-- Pass 14 round 10: only a table role line list can be chosen.
			if type(lines) == "table" then
				chosen = lines
				break
			end
		end
	end
	local out = {}
	local seen = {}
	for index = 1, math.min(#chosen, NpcTalk.MAX_TOTAL) do
		-- Pass 30 round 10: guard the line clip call inside pcall.
		local okLine, line = pcall(clipLine, chosen[index])
		if okLine and line ~= "" then
			if not seen[line] then
				seen[line] = true
				-- Pass 39 round 07: guard the default line insert inside pcall.
				pcall(function()
					table.insert(out, line)
				end)
			end
		end
	end
	if #out == 0 then
		return { "Morning." }
	end
	return out
end

-- Pass 60 target 4: no prompt can open with an empty or placeholder line.
local PLACEHOLDER_LINES = { [""] = true, ["..."] = true, ["tbd"] = true, ["todo"] = true, ["placeholder"] = true, ["line"] = true, ["text"] = true, ["villager"] = true, ["humanoid"] = true }
local function talkLineUsable(value: any): boolean
	local ok, line = pcall(clipLine, value)
	if not ok or type(line) ~= "string" or line == "" then
		return false
	end
	local okLower, lower = pcall(string.lower, line)
	if not okLower or type(lower) ~= "string" or PLACEHOLDER_LINES[lower] == true then
		return false
	end
	return true
end
local function sanitizeTalkLines(lines: any): { string }
	local out = {}
	local seen = {}
	if type(lines) == "table" then
		for _, value in ipairs(lines) do
			if talkLineUsable(value) then
				local ok, line = pcall(clipLine, value)
				if ok and type(line) == "string" and line ~= "" and not seen[line] then
					seen[line] = true
					table.insert(out, line)
					if #out >= NpcTalk.MAX_TOTAL then
						break
					end
				end
			end
		end
	end
	if #out == 0 then
		for _, value in ipairs(NpcTalk.DEFAULT) do
			if talkLineUsable(value) then
				local ok, line = pcall(clipLine, value)
				if ok and type(line) == "string" and line ~= "" then
					table.insert(out, line)
				end
			end
		end
	end
	if #out == 0 then
		return { "Morning." }
	end
	return out
end

-- The people: a model with a Humanoid that is not a player's character. Card-only girls are skipped.
local function inTownFolk(model): boolean
	local okHere, start = pcall(function()
		return model.Parent
	end)
	if not okHere then
		return false
	end
	local parent = start
	while parent do
		-- Pass 19 round 9: guard the parent Name and Parent reads inside pcall.
		local okParent, name, nextParent = pcall(function()
			return parent.Name, parent.Parent
		end)
		if not okParent then
			return false
		end
		if name == "TownFolk" then
			return true
		end
		parent = nextParent
	end
	return false
end

local function inCast(model): boolean
	local okHere, start = pcall(function()
		return model.Parent
	end)
	if not okHere or not start then
		return false
	end
	local parent = start
	while parent do
		local okParent, name, nextParent = pcall(function()
			return parent.Name, parent.Parent
		end)
		if not okParent then
			return false
		end
		if name == "HG_Cast" then
			return true
		end
		parent = nextParent
	end
	return false
end

-- Fault 4 (Studio Play): the saved HG_Cast models (Bram Oakes and the other cast models) are
-- part-built R6 models with no Humanoid and their own baked TalkPrompt. They are talkable cast,
-- not creatures, so NpcTalk adopts their prompt without weakening isPerson's Humanoid check.
local function isCastNpc(model): boolean
	local okModel, isModel = pcall(function()
		return model:IsA("Model")
	end)
	if not okModel or not isModel then
		return false
	end
	local okName, rawName = pcall(function()
		return model.Name
	end)
	if not okName or type(rawName) ~= "string" then
		return false
	end
	if string.sub(rawName, 1, 5) == "Girl_" then
		return false
	end
	if not inCast(model) then
		return false
	end
	-- Pass 28 round 09: guard the player-character lookup inside pcall.
	local okPlayer, player = pcall(function()
		return Players:GetPlayerFromCharacter(model)
	end)
	if not okPlayer then
		return false
	end
	return player == nil
end

local function isPerson(model): boolean
	-- Pass 14 round 9: a non-Instance model is not a person.
	local okModel, isModel = pcall(function()
		return model:IsA("Model")
	end)
	-- Pass 26 round 05: guard the Humanoid lookup inside pcall.
	local okHuman, hasHuman = pcall(function()
		if not okModel or not isModel or not model:FindFirstChildOfClass("Humanoid") then
			return false
		end
		return true
	end)
	if not okHuman or not hasHuman then
		return false
	end
	-- Pass 16 round 7: a non-string model Name is not a person.
	if type(model.Name) ~= "string" then
		return false
	end
	if string.sub(model.Name, 1, 5) == "Girl_" then
		return false
	end
	-- Pass 25 round 05: guard the PersonName attribute read inside pcall.
	local okAttr, attrName = pcall(function()
		local attrName = model:GetAttribute("PersonName")
		return attrName
	end)
	if not okAttr then
		attrName = nil
	end
	local blankName = type(attrName) == "string" and attrName ~= "" and trim(attrName) == ""
	-- Pass 25 round 05: guard the unnamed-person check inside pcall.
	local okOutsideName, outsideWithoutName = pcall(function()
		if model:GetAttribute("PersonName") == nil and not inTownFolk(model) then
			return true
		end
		return false
	end)
	if not okOutsideName then
		return false
	end
	if outsideWithoutName or (blankName and not inTownFolk(model)) then
		return false
	end
	-- Pass 19 round 10: guard the parent Name and Parent reads inside pcall.
	local okStart, start = pcall(function()
		return model.Parent
	end)
	if not okStart then
		return false
	end
	local parent = start
	while parent do
		local okParent, isGirls, nextParent = pcall(function()
			return parent.Name == "DeepWellGirls", parent.Parent
		end)
		if not okParent then
			return false
		end
		if isGirls then
			return false
		end
		parent = nextParent
	end
	-- Pass 39 round 05: guard the PlayerFromCharacter check inside pcall.
	local okPlayer, freeModel = pcall(function()
		return Players:GetPlayerFromCharacter(model) == nil
	end)
	return if okPlayer then freeModel == true else false
end

local function titleName(value: string): string
	return string.gsub(value, "(%a)([%a']*)", function(head, tail)
		return string.upper(head) .. string.lower(tail)
	end)
end

-- Pass 47 round 06: reject placeholder or internal model ids in a speaker name.
local function internalName(value: string): boolean
	local ok, name = pcall(function()
		return trim(value)
	end)
	if not ok or type(name) ~= "string" then
		return true
	end
	if name == "" or name == "Humanoid" or name == NpcTalk.PROMPT then
		return true
	end
	return string.find(name, "^Person_", 1) ~= nil or string.find(name, "^Girl_", 1) ~= nil
end

-- The real name to reveal in the talk box after the player presses Talk.
local function nameFor(model): string
	-- Pass 21 round 09: guard the PersonName attribute read.
	local okAttr, attr = pcall(function()
		return model:GetAttribute("PersonName")
	end)
	if not okAttr then
		attr = nil
	end
	if type(attr) == "string" then
		-- Pass 38 round 09: guard the attr trim call inside pcall.
		local okShownAttr, shown = pcall(function()
			local shown = trim(attr)
			return shown
		end)
		if not okShownAttr then
			shown = nil
		end
		if type(shown) == "string" and shown ~= "" and not internalName(shown) then
			return shown
		end
	end
	-- Pass 21 round 13: guard the Humanoid lookup in nameFor.
	local okHuman, humanoid = pcall(function()
		return model:FindFirstChildOfClass("Humanoid")
	end)
	if not okHuman then
		humanoid = nil
	end
	-- Pass 19 round 8: read the humanoid DisplayName inside pcall.
	local okDisplay, displayName = pcall(function()
		return humanoid and humanoid.DisplayName or ""
	end)
	if not okDisplay then
		displayName = ""
	end
	if type(displayName) == "string" then
		-- Pass 38 round 10: guard the displayName trim call inside pcall.
		local okShownDisplay, shown = pcall(function()
			local shown = trim(displayName)
			return shown
		end)
		if not okShownDisplay then
			shown = nil
		end
		if type(shown) ~= "string" then
			shown = ""
		end
		-- Pass 47 round 06: a placeholder display name must not hide the real PersonId name.
		if type(shown) == "string" and internalName(shown) then
			shown = ""
		end
		-- Pass 29 round 14: guard the raw model Name compare inside pcall.
		local okRawName, rawModelName = pcall(function()
			return model.Name
		end)
		if shown ~= "" and shown ~= "Humanoid" and (not okRawName or shown ~= rawModelName) then
			return shown
		end
	end
	-- Fault 2 (Studio Play): a model with PersonId but a missing or blank PersonName still shows
	-- the proper display name (Pip, Marlow) instead of its raw model name.
	if okAttr then
		local okId, personId = pcall(function()
			return model:GetAttribute("PersonId")
		end)
		if okId and type(personId) == "string" then
			local known = NpcTalk.NAMES[trim(personId)]
			if type(known) == "string" and known ~= "" then
				return known
			end
			-- Pass 45 round 08: legacy uppercase PersonId values still show the proper name.
			local okLower, lowerId = pcall(function()
				return string.lower(trim(personId))
			end)
			local lowerKnown = if okLower and type(lowerId) == "string" then NpcTalk.NAMES[lowerId] else nil
			if type(lowerKnown) == "string" and lowerKnown ~= "" then
				return lowerKnown
			end
		end
	end
	-- Pass 15 round 14: a non-string model Name falls back to the prompt label.
	-- Pass 22 round 15: guard the fallback model Name read inside pcall.
	local okName, rawName = pcall(function()
		local rawName = model.Name
		return rawName
	end)
	if not okName then
		rawName = nil
	end
	if type(rawName) ~= "string" then
		rawName = NpcTalk.PROMPT
	end
	local label = string.gsub(rawName, "^Person_", "")
	-- Pass 40 round 07: guard the label cleanup inside pcall.
	pcall(function()
		label = string.gsub(label, "^Girl_", "")
		label = string.gsub(label, "_", " ")
	end)
	-- Pass 38 round 11: guard the final label trim call inside pcall.
	local okLabel, trimmedLabel = pcall(function()
		local trimmedLabel = trim(label)
		return trimmedLabel
	end)
	if okLabel and type(trimmedLabel) == "string" then
		label = trimmedLabel
	end
	if label == "" then
		return NpcTalk.PROMPT
	end
	-- Pass 34 round 11: guard the titleName call inside pcall.
	local okTitle, titled = pcall(function()
		return titleName(label)
	end)
	if okTitle and type(titled) == "string" and titled ~= "" then
		return titled
	end
	return label
end

local function lastLineFor(model)
	-- Pass 22 round 16: guard the HG_LastLine lookup inside pcall.
	local okFind, said = pcall(function()
		local said = model:FindFirstChild("HG_LastLine")
		return said
	end)
	if not okFind then
		said = nil
	end
	if said then
		-- Pass 17 round 8: guard the said IsA check inside pcall.
		local okSaid, isSaid = pcall(function()
			return said:IsA("StringValue")
		end)
		if not okSaid or not isSaid then
			pcall(function()
				said:Destroy()
			end)
			said = nil
		end
	end
	if not said then
		-- Pass 20 round 19: guard creating and attaching the last line; a failed attach still returns a detached value.
		local okMake, made = pcall(function()
			local fresh = Instance.new("StringValue")
			fresh.Name = "HG_LastLine"
			fresh.Value = ""
			fresh.Parent = model
			return fresh
		end)
		if okMake and made then
			-- Pass 44 round 06: guard adopting the made last-line marker inside pcall.
			pcall(function()
				said = made
			end)
		end
	end
	if not said then
		-- Pass 29 round 15: guard the detached fallback last-line value inside pcall.
		-- Pass 37 round 05: guard the fallback last-line creation inside pcall.
		local okFallback, fallback = pcall(function()
			local fresh = Instance.new("StringValue")
			fresh.Name = "HG_LastLine"
			fresh.Value = ""
			return fresh
		end)
		if okFallback then
			said = fallback
		else
			said = nil
		end
		if not said then
			local okFallback, fallback = pcall(function()
				said = Instance.new("StringValue")
				said.Name = "HG_LastLine"
				said.Value = ""
				return said
			end)
			if not okFallback then
				said = nil
			else
				said = fallback
			end
		end
	end
	return said
end

local started = false
local wiredPrompts = {}
local wiredClicks = {}
local remoteWired = false
local wiredRemote: any = nil
local remoteConnection: any = nil
local activeRemote: any = nil
local playersWired = false
local last = {}
local closed = 0
-- Pass 61 target 3: ignore a leftover second event from the same press that closed a talk.
local lastClose = {}
local function samePressClose(player, model, now): boolean
	local closedPrev = lastClose[player]
	if closedPrev == nil or closedPrev.who ~= model then
		return false
	end
	local at = closedPrev.at
	return type(at) == "number" and at == at and math.abs(at) ~= math.huge and type(now) == "number" and now - at >= 0 and now - at < NpcTalk.DOUBLE_EVENT
end
local function markPressClose(player, model, now)
	lastClose[player] = { who = model, at = now }
end

-- Pass 47 rounds 01-03: remember which player opened the talk and ask People to face
-- them while it is open, then return to home facing for a moment after any close route.
local function endTalkFace(model)
	if model == nil then
		return
	end
	pcall(function()
		model:SetAttribute("HG_TalkHold", nil)
		model:SetAttribute("HG_TalkUserId", nil)
		model:SetAttribute("HG_TalkReturn", os.clock() + 1.5)
	end)
end

-- Pass 56 target 1: one talk hold per player per model. Two players can talk to the same
-- person; closing one only drops that player's hold and keeps the other prompt open.
local talkHolds = {}
local function publishHolds(model): boolean
	local now = os.clock()
	local list = talkHolds[model]
	local chosen = nil
	local maxExpiry = nil
	if type(list) == "table" then
		for owner, expiry in pairs(list) do
			local okUid, uid = pcall(function()
				return owner.UserId
			end)
			if okUid and type(expiry) == "number" and expiry == expiry and math.abs(expiry) ~= math.huge and expiry > now then
				if maxExpiry == nil or expiry > maxExpiry then
					maxExpiry = expiry
					chosen = uid
				end
			else
				list[owner] = nil
			end
		end
		if next(list) == nil then
			talkHolds[model] = nil
		end
	end
	pcall(function()
		if chosen == nil then
			model:SetAttribute("HG_TalkHold", nil)
			model:SetAttribute("HG_TalkUserId", nil)
		else
			model:SetAttribute("HG_TalkHold", maxExpiry)
			model:SetAttribute("HG_TalkUserId", chosen)
		end
	end)
	return chosen ~= nil
end
local function acquireHold(player, model)
	local list = talkHolds[model]
	if type(list) ~= "table" then
		list = {}
		talkHolds[model] = list
	end
	list[player] = os.clock() + NpcTalk.HOLD_SECONDS
	publishHolds(model)
end
local function releaseHold(player, model): boolean
	local list = talkHolds[model]
	if type(list) == "table" then
		list[player] = nil
	end
	local busy = publishHolds(model)
	if not busy then
		pcall(function()
			local said = model:FindFirstChild("HG_LastLine")
			if said and said:IsA("StringValue") then
				said.Value = ""
			end
		end)
		pcall(function()
			endTalkFace(model)
		end)
	end
	return busy
end

-- Pass 48: a finished talk clears the matching named-NPC guidance hint on the server.
-- It runs for every close route and does not look at whether the guidance card is visible.
local function finishGuidance(player, model)
	pcall(function()
		local ok, Guidance = pcall(function()
			return require(script.Parent:WaitForChild("Guidance", 2))
		end)
		if ok and Guidance and type(Guidance.talkDone) == "function" then
			Guidance.talkDone(player, model)
		end
	end)
end

-- Fault 3 (Studio Play): a real mouse click or touch tap on a person opens the same talk box as
-- the E prompt. Server ClickDetector.MouseClick fires for mouse clicks and touch taps.
-- Pass 54 target 1: release any stale talk hold this player still has on another folk model.
local function releaseStaleTalks(player: Player, keepModel: Instance?)
	-- Pass 55 target 3 + pass 56 target 1: a nil keepModel clears this player from every model hold.
	-- Other players still holding the same model stay open and keep their line.
	if player == nil then
		return
	end
	pcall(function()
		local folk = workspace:FindFirstChild("TownFolk")
		if not folk then
			return
		end
		for _, model in ipairs(folk:GetChildren()) do
			if model ~= keepModel then
				local hadHold = type(talkHolds[model]) == "table" and talkHolds[model][player] ~= nil
				local okUid, uid = pcall(function()
					return model:GetAttribute("HG_TalkUserId")
				end)
				if hadHold or (okUid and uid == player.UserId) then
					releaseHold(player, model)
				end
			end
		end
	end)
end

local function clickSpeak(player, model)
	-- Pass 52 round 19: a click or prompt event without a player is ignored before state writes.
	if player == nil then
		return
	end
	local remote = activeRemote
	local okRemote, isRemote = pcall(function()
		return remote:IsA("RemoteEvent")
	end)
	if not okRemote or not isRemote then
		return
	end
	-- Pass 28 round 04: guard nameFor inside pcall; a failed name read uses the generic label.
	local okShown, shown = pcall(function()
		return nameFor(model)
	end)
	local shownName = if okShown and type(shown) == "string" and shown ~= "" then shown else NpcTalk.PROMPT
	-- Pass 28 round 05: guard lastLineFor inside pcall; a failed lookup leaves no last-line value.
	local okSaid, said = pcall(function()
		return lastLineFor(model)
	end)
	if not okSaid then
		said = nil
	end
	-- Pass 36 round 12: guard the previous press read inside pcall.
	local okPrevious, previous = pcall(function()
		local previous = last[player]
		return previous
	end)
	if not okPrevious then
		previous = nil
	end
	-- Pass 36 round 11: guard the now clock read inside pcall.
	local okNow, now = pcall(function()
		local now = os.clock()
		return now
	end)
	if not okNow then
		now = 0
	end
	-- Pass 36 round 09: guard the previous press time read inside pcall.
	local okPrevAt, previousAt = pcall(function()
		local previousAt = previous and previous.at
		return previousAt
	end)
	if not okPrevAt then
		previousAt = nil
	end
	local recent = type(previousAt) == "number" and previousAt == previousAt and math.abs(previousAt) ~= math.huge
	-- Pass 61 target 3: a leftover second event from the closing press must not reopen.
	if samePressClose(player, model, now) then
		return
	end
	-- Pass 50: one touch tap can fire prompt and click together; ignore the duplicate.
	if previous and previous.who == model and recent and now - previousAt < NpcTalk.DOUBLE_EVENT then
		return
	end
	if previous and previous.who == model and recent and now - previousAt < NpcTalk.SECOND_PRESS then
		-- Pass 36 round 10: guard the second press last clear inside pcall.
		pcall(function()
			last[player] = nil
		end)
		-- Pass 61 target 3: mark this press closed so its second event cannot reopen.
		pcall(function()
			markPressClose(player, model, now)
		end)
		pcall(function()
			releaseHold(player, model)
		end)
		finishGuidance(player, model)
		pcall(function()
			remote:FireClient(player, shownName, {})
		end)
		pcall(function()
			model:SetAttribute("HG_TalkClosed", safeCount(model:GetAttribute("HG_TalkClosed")) + 1)
		end)
		closed += 1
		pcall(function()
			workspace:SetAttribute("HG_TalkClosed", closed)
		end)
		return
	end
	-- Pass 28 round 06: guard the previous speaker Parent and child lookups inside pcall.
	local okPrevParent, prevAlive = pcall(function()
		return previous.who.Parent
	end)
	if previous ~= nil and previous.who ~= nil and previous.who ~= model then
		-- Pass 51: switching speakers counts the old talk even when that speaker is gone.
		finishGuidance(player, previous.who)
	end
	if previous and previous.who and previous.who ~= model and okPrevParent and prevAlive then
		local okOldFind, oldSaid = pcall(function()
			return previous.who:FindFirstChild("HG_LastLine")
		end)
		if not okOldFind then
			oldSaid = nil
		end
		local okOld, isOld = pcall(function()
			return oldSaid:IsA("StringValue")
		end)
		local oldBusy = false
		pcall(function()
			oldBusy = releaseHold(player, previous.who)
		end)
		if oldSaid and okOld and isOld and not oldBusy then
			pcall(function()
				oldSaid.Value = ""
			end)
		end
		finishGuidance(player, previous.who)
	end
	-- Pass 54 target 1: one talk per player; close any old speaker before this one holds.
	releaseStaleTalks(player, model)
	-- Pass 35 round 09: guard the click last press write inside pcall.
	pcall(function()
		lastClose[player] = nil
	end)
	pcall(function()
		last[player] = { who = model, at = now }
	end)
	-- Pass 56 target 1: add this player's own hold without dropping another player's hold.
	pcall(function()
		acquireHold(player, model)
	end)
	-- Pass 48: clear an old return window before this talk holds the walker.
	pcall(function()
		model:SetAttribute("HG_TalkReturn", nil)
	end)
	-- Pass 47 round 01: record the speaker so People can face this player, not the nearest one.
	pcall(function()
		model:SetAttribute("HG_TalkUserId", player.UserId)
	end)
	-- Pass 28 round 07: guard the model Name read before linesFor inside pcall.
	local okModelName, modelName = pcall(function()
		return model.Name
	end)
	if not okModelName or type(modelName) ~= "string" then
		modelName = NpcTalk.PROMPT
	end
	-- Pass 35 round 10: guard the click linesFor call inside pcall.
	local okLines, lines = pcall(function()
		local lines = NpcTalk.linesFor(modelName, model)
		return lines
	end)
	if not okLines or type(lines) ~= "table" then
		lines = NpcTalk.DEFAULT
	end
	-- Pass 60 target 4: filter empty and placeholder lines on the click route too.
	lines = sanitizeTalkLines(lines)
	pcall(function()
		said.Value = table.concat(lines, " / ")
	end)
	pcall(function()
		model:SetAttribute("HG_TalkCount", safeCount(model:GetAttribute("HG_TalkCount")) + 1)
	end)
	pcall(function()
		remote:FireClient(player, shownName, lines)
	end)
end

local function attachClick(model)
	local host = nil
	for _, name in ipairs({ "Torso", "Head", "HumanoidRootPart" }) do
		local okFind, part = pcall(function()
			return model:FindFirstChild(name)
		end)
		local okPart, isPart = pcall(function()
			return part:IsA("BasePart")
		end)
		if okFind and okPart and isPart then
			-- Pass 43 round 05: guard the direct part host store inside pcall.
			pcall(function()
				host = part
			end)
			break
		end
	end
	if not host then
		local okDesc, desc = pcall(function()
			return model:GetDescendants()
		end)
		if okDesc and type(desc) == "table" then
			for _, d in ipairs(desc) do
				local okPart, isPart = pcall(function()
					return d:IsA("BasePart")
				end)
				if okPart and isPart then
					-- Pass 43 round 06: guard the descendant part host store inside pcall.
					pcall(function()
						host = d
					end)
					break
				end
			end
		end
	end
	if not host then
		return nil
	end
	-- People.build keeps NPC parts out of queries; the torso must be queryable for the mouse or
	-- finger to hit the ClickDetector.
	pcall(function()
		host.CanQuery = true
	end)
	-- Pass 46 round 10: keep the query host out of the walker group so ray and mouse hits use default.
	pcall(function()
		host.CollisionGroup = "Default"
	end)
	local detector = nil
	local okFindClick, found = pcall(function()
		return model:FindFirstChild(NpcTalk.CLICK, true) or host:FindFirstChild(NpcTalk.CLICK)
	end)
	if okFindClick and found then
		local okClickIs, isClick = pcall(function()
			return found:IsA("ClickDetector")
		end)
		if okClickIs and isClick then
			-- Pass 42 round 06: guard the existing click detector store inside pcall.
			pcall(function()
				detector = found
			end)
		else
			pcall(function()
				found:Destroy()
			end)
		end
	end
	if not detector then
		local okMake = pcall(function()
			detector = Instance.new("ClickDetector")
			detector.Name = "HG_TalkClick"
			detector.Parent = host
		end)
		if not okMake then
			-- Pass 44 round 07: guard the detector fallback clear inside pcall.
			pcall(function()
				detector = nil
			end)
		end
	end
	if not detector then
		return nil
	end
	pcall(function()
		detector.MaxActivationDistance = NpcTalk.REACH
	end)
	if not wiredClicks[detector] then
		local okClick = pcall(function()
			detector.MouseClick:Connect(function(player)
				-- Pass 28 round 08: a click handler must not throw into the event dispatch.
				pcall(function()
					clickSpeak(player, model)
				end)
			end)
		end)
		if okClick then
			-- Pass 41 round 06: guard the wired click mark inside pcall.
			pcall(function()
				wiredClicks[detector] = true
			end)
		end
	end
	return detector
end

local lostSpeakerWired = false

local function resetPlayerTalk(player)
	local previous = last[player]
	if previous and previous.who ~= nil then
		-- Pass 51: finish the guidance talk even when the speaker is already gone.
		finishGuidance(player, previous.who)
		pcall(function()
			previous.who:SetAttribute("HG_TalkReturn", nil)
		end)
		local okAlive, alive = pcall(function()
			return previous.who.Parent
		end)
		if okAlive and alive then
			local okOldFind, oldSaid = pcall(function()
				return previous.who:FindFirstChild("HG_LastLine")
			end)
			local oldBusy = false
			pcall(function()
				oldBusy = releaseHold(player, previous.who)
			end)
			if okOldFind then
				local okOld, isOld = pcall(function()
					return oldSaid and oldSaid:IsA("StringValue")
				end)
				if oldSaid and okOld and isOld and not oldBusy then
					pcall(function()
						oldSaid.Value = ""
					end)
				end
			end
			finishGuidance(player, previous.who)
		end
	end
	-- Pass 55 target 3: a leave or respawn clears every stale hold for this player.
	releaseStaleTalks(player, nil)
	pcall(function()
		last[player] = nil
		lastClose[player] = nil
	end)
	-- Pass 50: death or respawn closes the client box so TalkPage and TalkPages clear at once.
	local remote = activeRemote
	if remote then
		pcall(function()
			if remote:IsA("RemoteEvent") then
				remote:FireClient(player, "", {})
			end
		end)
	end
end

-- Pass 59 target 4: a dead body drops its talk hold at once, not only after CharacterRemoving.
local playerLifeLinks = {}
local function watchPlayerLife(player)
	if player == nil then
		return
	end
	local old = playerLifeLinks[player]
	if type(old) == "table" then
		for _, link in ipairs(old) do
			pcall(function()
				if link and type(link.Disconnect) == "function" then
					link:Disconnect()
				end
			end)
		end
	end
	local links = {}
	playerLifeLinks[player] = links
	local function watchCharacter(character)
		resetPlayerTalk(player)
		local okHumanoid, hum = pcall(function()
			return character and character:FindFirstChildOfClass("Humanoid")
		end)
		if okHumanoid and hum then
			local okDied, diedLink = pcall(function()
				return hum.Died:Connect(function()
					resetPlayerTalk(player)
				end)
			end)
			if okDied and diedLink then
				table.insert(links, diedLink)
			end
		end
	end
	pcall(function()
		watchCharacter(player.Character)
	end)
	local okAdded, addedLink = pcall(function()
		return player.CharacterAdded:Connect(function(character)
			watchCharacter(character)
		end)
	end)
	if okAdded and addedLink then
		table.insert(links, addedLink)
	end
end

local function closeLostSpeakers()
	local vanished = {}
	for player, previous in pairs(last) do
		local okAlive, alive = pcall(function()
			-- Pass 50: a speaker moved out of workspace is gone even when its Parent is set.
			return previous ~= nil and previous.who ~= nil and previous.who.Parent ~= nil and previous.who:IsDescendantOf(workspace) == true
		end)
		if not okAlive or not alive then
			if previous ~= nil and previous.who ~= nil then
				-- Pass 62 target 4: a replaced or respawned speaker releases the old hold at once.
				pcall(function()
					releaseHold(player, previous.who)
				end)
				pcall(function()
					endTalkFace(previous.who)
				end)
				-- Pass 51: clear the vanished speaker's hold and count the talk for the guide.
				pcall(function()
					previous.who:SetAttribute("HG_TalkHold", nil)
				end)
				pcall(function()
					previous.who:SetAttribute("HG_TalkReturn", nil)
				end)
				finishGuidance(player, previous.who)
			end
			table.insert(vanished, player)
		end
	end
	for _, player in ipairs(vanished) do
		pcall(function()
			last[player] = nil
		end)
		local remote = activeRemote
		if remote then
			pcall(function()
				if remote:IsA("RemoteEvent") then
					remote:FireClient(player, "", {})
				end
			end)
		end
	end
	for prompt in pairs(wiredPrompts) do
		local okGone, gone = pcall(function()
			return not prompt.Parent
		end)
		if okGone and gone then
			wiredPrompts[prompt] = nil
		end
	end
	for detector in pairs(wiredClicks) do
		local okClickGone, clickGone = pcall(function()
			return not detector or not detector.Parent
		end)
		if okClickGone and clickGone then
			wiredClicks[detector] = nil
		end
	end
end

-- Pass 61 target 4: hold the speaker while the player stays in range, and close clean if it walks out.
local rangeWired = false
local rangeLink = nil
local function modelTalkPosition(model)
	local ok, pos = pcall(function()
		if model == nil then
			return nil
		end
		for _, name in ipairs({ "HumanoidRootPart", "Head", "Torso" }) do
			local part = model:FindFirstChild(name)
			if part and part:IsA("BasePart") then
				return part.Position
			end
		end
		local primary = model.PrimaryPart
		if primary and primary:IsA("BasePart") then
			return primary.Position
		end
		if type(model.GetPivot) == "function" then
			local pivot = model:GetPivot()
			return pivot and pivot.Position
		end
		return nil
	end)
	return ok and pos or nil
end
local function playerTalkPosition(player)
	local ok, pos = pcall(function()
		local ch = player and player.Character
		local hrp = ch and ch:FindFirstChild("HumanoidRootPart")
		if hrp and hrp:IsA("BasePart") then
			return hrp.Position
		end
		return nil
	end)
	return ok and pos or nil
end
local function closeRangeTalk(player, previous)
	if player == nil or previous == nil or last[player] ~= previous then
		return
	end
	local model = previous.who
	if model ~= nil then
		pcall(function()
			releaseHold(player, model)
		end)
		pcall(function()
			local said = model:FindFirstChild("HG_LastLine")
			if said and said:IsA("StringValue") then
				said.Value = ""
			end
		end)
		pcall(function()
			endTalkFace(model)
		end)
		finishGuidance(player, model)
	end
	pcall(function()
		last[player] = nil
		lastClose[player] = nil
	end)
	local remote = activeRemote
	if remote then
		pcall(function()
			if remote:IsA("RemoteEvent") then
				remote:FireClient(player, "", {})
			end
		end)
	end
	if model ~= nil then
		pcall(function()
			model:SetAttribute("HG_TalkClosed", safeCount(model:GetAttribute("HG_TalkClosed")) + 1)
		end)
	end
	pcall(function()
		closed += 1
		workspace:SetAttribute("HG_TalkClosed", closed)
		workspace:SetAttribute("HG_TalkRangeClosed", safeCount(workspace:GetAttribute("HG_TalkRangeClosed")) + 1)
	end)
end
local function refreshTalkRanges()
	-- Pass 62 target 4: close a talk whose speaker model vanished or was replaced.
	pcall(closeLostSpeakers)
	local now = os.clock()
	local outOfRange = {}
	for player, previous in pairs(last) do
		local model = previous and previous.who
		local alive = false
		if model ~= nil then
			pcall(function()
				alive = model.Parent ~= nil and model:IsDescendantOf(workspace) == true
			end)
		end
		if alive then
			local speakerPos = modelTalkPosition(model)
			local playerPos = playerTalkPosition(player)
			if speakerPos and playerPos then
				local d = (speakerPos - playerPos).Magnitude
				if d == d and math.abs(d) ~= math.huge then
					if d <= NpcTalk.REACH then
						local list = talkHolds[model]
						if type(list) == "table" and list[player] ~= nil then
							list[player] = now + NpcTalk.HOLD_SECONDS
							pcall(function()
								publishHolds(model)
							end)
						end
					elseif d > NpcTalk.REACH + NpcTalk.RANGE_MARGIN then
						table.insert(outOfRange, { player = player, previous = previous })
					end
				end
			end
		end
	end
	for _, item in ipairs(outOfRange) do
		pcall(function()
			closeRangeTalk(item.player, item.previous)
		end)
	end
end

-- Pass 62 target 4: a newly added or respawned NPC model is wired talkable straight away.
local relinkWired = false
local relinkLink = nil
local relinkQueued = false
local function queueRelink()
	if relinkQueued then
		return
	end
	relinkQueued = true
	local function run()
		relinkQueued = false
		pcall(closeLostSpeakers)
		pcall(NpcTalk.start)
	end
	if task and task.defer then
		pcall(task.defer, run)
	else
		run()
	end
end

function NpcTalk.start()
	-- Pass 14 round 11: a corrupt prompt range falls back to the default ten studs.
	if type(NpcTalk.REACH) ~= "number" or NpcTalk.REACH ~= NpcTalk.REACH or math.abs(NpcTalk.REACH) == math.huge or NpcTalk.REACH <= 0 then
		NpcTalk.REACH = 10
	end
	-- Pass 15 round 15: a corrupt line cap falls back to three lines.
	if type(NpcTalk.MAX_LINES) ~= "number" or NpcTalk.MAX_LINES ~= NpcTalk.MAX_LINES or math.abs(NpcTalk.MAX_LINES) == math.huge or NpcTalk.MAX_LINES < 1 then
		NpcTalk.MAX_LINES = 3
	end
	NpcTalk.MAX_LINES = math.floor(NpcTalk.MAX_LINES)
	-- Pass 49: keep the full conversation for paging; three lines is only the first page.
	if type(NpcTalk.MAX_TOTAL) ~= "number" or NpcTalk.MAX_TOTAL ~= NpcTalk.MAX_TOTAL or math.abs(NpcTalk.MAX_TOTAL) == math.huge or NpcTalk.MAX_TOTAL < NpcTalk.MAX_LINES or NpcTalk.MAX_TOTAL > 24 then
		NpcTalk.MAX_TOTAL = 24
	end
	NpcTalk.MAX_TOTAL = math.floor(NpcTalk.MAX_TOTAL)
	-- Pass 16 round 8: a corrupt line length falls back to 46.
	if type(NpcTalk.MAX_LINE) ~= "number" or NpcTalk.MAX_LINE ~= NpcTalk.MAX_LINE or math.abs(NpcTalk.MAX_LINE) == math.huge or NpcTalk.MAX_LINE < 1 then
		NpcTalk.MAX_LINE = 46
	end
	NpcTalk.MAX_LINE = math.floor(NpcTalk.MAX_LINE)
	-- Pass 16 round 9: a corrupt second-press window falls back to 12 seconds.
	if type(NpcTalk.SECOND_PRESS) ~= "number" or NpcTalk.SECOND_PRESS ~= NpcTalk.SECOND_PRESS or math.abs(NpcTalk.SECOND_PRESS) == math.huge or NpcTalk.SECOND_PRESS <= 0 then
		NpcTalk.SECOND_PRESS = 12
	end
	-- Pass 50: one tap that fires both prompt and click is ignored, not treated as a second press.
	if type(NpcTalk.DOUBLE_EVENT) ~= "number" or NpcTalk.DOUBLE_EVENT ~= NpcTalk.DOUBLE_EVENT or math.abs(NpcTalk.DOUBLE_EVENT) == math.huge or NpcTalk.DOUBLE_EVENT <= 0 then
		NpcTalk.DOUBLE_EVENT = 0.35
	end
	-- Pass 15 round 16: a corrupt talk hold duration falls back to 25 seconds.
	if type(NpcTalk.HOLD_SECONDS) ~= "number" or NpcTalk.HOLD_SECONDS ~= NpcTalk.HOLD_SECONDS or math.abs(NpcTalk.HOLD_SECONDS) == math.huge or NpcTalk.HOLD_SECONDS <= 0 then
		NpcTalk.HOLD_SECONDS = 25
	end
	-- Pass 23 round 07: guard the existing remote lookup inside pcall.
	local okRemoteFind, remote = pcall(function()
		local remote = ReplicatedStorage:FindFirstChild(NpcTalk.REMOTE)
		return remote
	end)
	if not okRemoteFind then
		remote = nil
	end
	-- Pass 18 round 15: guard the existing remote IsA check inside pcall.
	local okRemote, isRemote = pcall(function()
		return remote:IsA("RemoteEvent")
	end)
	if remote and (not okRemote or not isRemote) then
		-- Pass 21 round 10: a malformed old remote cannot stop talk setup.
		pcall(function()
			remote:Destroy()
		end)
		remote = nil
	end
	if not remote then
		-- Pass 27 round 06: guard creating, naming and attaching the new remote inside pcall.
		local okMakeRemote = pcall(function()
			remote = Instance.new("RemoteEvent")
			remote.Name = NpcTalk.REMOTE
			remote.Parent = ReplicatedStorage
		end)
		if not okMakeRemote then
			remote = nil
		end
	end

	activeRemote = remote
	if wiredRemote ~= nil and wiredRemote ~= remote then
		-- Pass 12 round 8: disconnect the old remote listener before wiring the new remote.
		if remoteConnection and type(remoteConnection.Disconnect) == "function" then
			pcall(function()
				remoteConnection:Disconnect()
			end)
		end
		-- Pass 42 round 07: guard clearing the old remote connection and mark inside pcall.
		pcall(function()
			remoteConnection = nil
			remoteWired = false
		end)
	end
	if not remoteWired then
		-- Pass 41 round 07: guard the remote wired mark inside pcall.
		pcall(function()
			remoteWired = true
		end)
		if not playersWired and Players.PlayerRemoving and Players.PlayerRemoving.Connect then
			-- Pass 41 round 08: guard the players wired mark inside pcall.
			pcall(function()
				playersWired = true
			end)
			-- Pass 27 round 07: guard the PlayerRemoving connection inside pcall.
			local okPlayerRemoving = pcall(function()
			Players.PlayerRemoving:Connect(function(player)
				local previous = last[player]
				if previous and previous.who and previous.who.Parent then
					pcall(function()
						releaseHold(player, previous.who)
					end)
				end
				-- Pass 56 target 1: a leaving player drops only their own holds on every model.
				pcall(function()
					releaseStaleTalks(player, nil)
				end)
				last[player] = nil
				lastClose[player] = nil
				local links = playerLifeLinks[player]
				if type(links) == "table" then
					for _, link in ipairs(links) do
						pcall(function()
							if link and type(link.Disconnect) == "function" then
								link:Disconnect()
							end
						end)
					end
				end
				playerLifeLinks[player] = nil
			end)
			end)
		end
		-- Pass 46 round 07: a player who leaves and rejoins starts with no stale talk state.
		if Players.PlayerAdded and Players.PlayerAdded.Connect then
			local okPlayerAdded = pcall(function()
				Players.PlayerAdded:Connect(function(player)
					resetPlayerTalk(player)
					-- Pass 59 target 4: death and respawn drop the hold and allow a new talk.
					watchPlayerLife(player)
					-- Pass 46 round 09: death and respawn also clear server talk state.
					local okCharacterRemoving = pcall(function()
						player.CharacterRemoving:Connect(function()
							resetPlayerTalk(player)
						end)
					end)
					if not okCharacterRemoving then
						okCharacterRemoving = false
					end
				end)
			end)
			if not okPlayerAdded then
				okPlayerAdded = false
			end
		end
		-- Pass 46 round 09: hook players already in the server for death and respawn cleanup.
		local okExistingPlayers = pcall(function()
			for _, player in ipairs(Players:GetPlayers()) do
				watchPlayerLife(player)
				local okCharacterRemoving = pcall(function()
					player.CharacterRemoving:Connect(function()
						resetPlayerTalk(player)
					end)
				end)
				if not okCharacterRemoving then
					okCharacterRemoving = false
				end
			end
		end)
		if not okExistingPlayers then
			okExistingPlayers = false
		end
		-- Pass 46 round 06: removing an NPC model mid-dialog closes its talk and drops last state.
		if not lostSpeakerWired and workspace.DescendantRemoving and workspace.DescendantRemoving.Connect then
			pcall(function()
				lostSpeakerWired = true
				workspace.DescendantRemoving:Connect(function()
					pcall(function()
						if task and task.defer then
							task.defer(closeLostSpeakers)
						else
							closeLostSpeakers()
						end
					end)
				end)
			end)
		end
		-- Pass 19 round 11: guard the OnServerEvent connect inside pcall.
		local okConnect, connection = pcall(function()
			return remote.OnServerEvent:Connect(function(player, action)
				-- Pass 52 round 18: only the exact string action from a real player can close a talk.
				if player == nil or type(action) ~= "string" then
					return
				end
				if action == "closed" then
					-- Pass 55 target 3: an X close drops every stale hold for this player at once.
					releaseStaleTalks(player, nil)
					local previous = last[player]
					-- Pass 37 round 06: guard the closed handler previous speaker Parent read inside pcall.
					local okClosedPrev, closedPrevAlive = pcall(function()
						if previous and previous.who and previous.who.Parent then
							return true
						end
						return false
					end)
					if okClosedPrev and closedPrevAlive then
						-- Pass 56 target 1: closing one player drops only that hold; another player stays open.
						local closedBusy = false
						pcall(function()
							closedBusy = releaseHold(player, previous.who)
						end)
						if not closedBusy then
							local said = previous.who:FindFirstChild("HG_LastLine")
							pcall(function()
								if said and said:IsA("StringValue") then
									said.Value = ""
								end
							end)
						end
						finishGuidance(player, previous.who)
					end
					last[player] = nil
					lastClose[player] = nil
				end
			end)
		end)
		if okConnect then
			wiredRemote = remote
			remoteConnection = connection
		else
			-- Pass 43 round 07: guard the remote wired fallback clear inside pcall.
			pcall(function()
				remoteWired = false
			end)
		end
	end

	local dressed, prompts, totalPrompts = 0, 0, 0
	-- Pass 22 round 13: guard the workspace descendant scans inside pcall.
	local okModels, models = pcall(function()
		return workspace:GetDescendants()
	end)
	if not okModels or type(models) ~= "table" then
		models = {}
	end
	for _, model in ipairs(models) do
		if isPerson(model) or isCastNpc(model) then
			-- Pass 22 round 14: guard the dressed attribute write inside pcall.
			pcall(function()
				model:SetAttribute("HG_TalkDressed", true)
			end)
			-- Pass 25 round 06: guard the existing prompt lookup inside pcall.
			local okFindPrompt, prompt = pcall(function()
				local prompt = model:FindFirstChild("HG_TalkPrompt")
				return prompt
			end)
			if not okFindPrompt then
				prompt = nil
			end
			if prompt then
				-- Pass 17 round 9: guard the existing prompt IsA check inside pcall.
				local okPrompt, isPrompt = pcall(function()
					return prompt:IsA("ProximityPrompt")
				end)
				if not okPrompt or not isPrompt then
					pcall(function()
						prompt:Destroy()
					end)
					prompt = nil
				end
			end
			local children = {}
			-- Pass 27 round 08: guard the child list scan inside pcall.
			local okChildren = pcall(function()
			for _, child in ipairs(model:GetChildren()) do
				table.insert(children, child)
			end
			end)
			for _, child in ipairs(children) do
				-- Pass 26 round 06: guard the child prompt Name read inside pcall.
				local okChildName, isPromptChild = pcall(function()
					if child ~= prompt and child.Name == "HG_TalkPrompt" then
						return true
					end
					return false
				end)
				if okChildName and isPromptChild then
					-- Pass 17 round 10: guard the child IsA check inside pcall.
					local okChild, isChild = pcall(function()
						return child:IsA("ProximityPrompt")
					end)
					if okChild and isChild then
						if prompt == nil then
							prompt = child
						else
							-- Pass 27 round 09: guard the duplicate child prompt destroy inside pcall.
							pcall(function()
								child:Destroy()
							end)
						end
					else
						-- Pass 27 round 09: guard the invalid child prompt destroy inside pcall.
						pcall(function()
							child:Destroy()
						end)
					end
				end
			end
			-- Pass 21 round 06: reuse a nested HG_TalkPrompt and destroy leftovers.
			local nestedPrompts = {}
			local okDesc, desc = pcall(function()
				return model:GetDescendants()
			end)
			if not okDesc or type(desc) ~= "table" then
				-- Pass 43 round 08: guard the prompt descendant fallback inside pcall.
				pcall(function()
					desc = {}
				end)
			end
			for _, d in ipairs(desc) do
				local okNested, isNested = pcall(function()
					return d:IsA("ProximityPrompt")
				end)
				-- Pass 26 round 07: guard the nested prompt Name read inside pcall.
				local okNestedName, isNestedPrompt = pcall(function()
					if d ~= prompt and d.Name == "HG_TalkPrompt" then
						return true
					end
					return false
				end)
				if okNestedName and isNestedPrompt then
					if okNested and isNested then
						-- Pass 39 round 08: guard the nested prompt insert inside pcall.
						pcall(function()
							table.insert(nestedPrompts, d)
						end)
					else
						pcall(function()
							d:Destroy()
						end)
					end
				end
			end
			for _, d in ipairs(nestedPrompts) do
				if prompt == nil then
					pcall(function()
						d.Parent = model
					end)
					-- Pass 27 round 10: guard the reattach check inside pcall.
					local okReattach, reattached = pcall(function()
						return d.Parent == model
					end)
					if okReattach and reattached then
						prompt = d
					else
						pcall(function()
							d:Destroy()
						end)
					end
				else
					pcall(function()
						d:Destroy()
					end)
				end
			end
			if not prompt and isCastNpc(model) then
				-- Fault 4 (Studio Play): adopt the HG_Cast model's own baked TalkPrompt.
				local okCastPrompt, castPrompt = pcall(function()
					return model:FindFirstChild("TalkPrompt", true)
				end)
				if okCastPrompt and castPrompt then
					local okCastIs, isCastPrompt = pcall(function()
						return castPrompt:IsA("ProximityPrompt")
					end)
					if okCastIs and isCastPrompt then
						-- Pass 44 round 08: guard adopting the cast baked prompt inside pcall.
						pcall(function()
							prompt = castPrompt
						end)
					end
				end
			end
			-- Pass 47 round 04: a cast model with its own TalkPrompt must not show a second prompt.
			local extraPrompts = {}
			local okExtraScan, extraScan = pcall(function()
				return model:GetDescendants()
			end)
			if okExtraScan and type(extraScan) == "table" then
				for _, d in ipairs(extraScan) do
					local okExtra, isExtra = pcall(function()
						return d:IsA("ProximityPrompt") and d.Name == "TalkPrompt"
					end)
					if okExtra and isExtra and d ~= prompt then
						table.insert(extraPrompts, d)
					end
				end
			end
			for _, d in ipairs(extraPrompts) do
				pcall(function()
					d:Destroy()
				end)
			end
			if not prompt then
				-- Pass 25 round 07: guard creating, naming and attaching the new prompt inside pcall.
				local okMake = pcall(function()
					prompt = Instance.new("ProximityPrompt")
					prompt.Name = "HG_TalkPrompt"
					prompt.Parent = model
				end)
				if not okMake or not prompt then
					if prompt then
						pcall(function()
							prompt:Destroy()
						end)
					end
					prompt = nil
				else
					prompts += 1
				end
			end
			if not prompt then
				-- Pass 45 round 07: skip a model whose talk prompt could not be made instead of counting and wiring it.
				continue
			end
			-- Pass 42 round 08: guard the total prompt counter increment inside pcall.
			pcall(function()
				totalPrompts += 1
			end)
			-- Pass 23 round 09: guard each prompt property write inside pcall.
			-- Pass 39 round 09: guard the prompt Name check inside pcall.
			local okKeep, keepObjectText = pcall(function()
				local keepObjectText = prompt and prompt.Name == "TalkPrompt"
				return keepObjectText
			end)
			if not okKeep then
				keepObjectText = false
			else
				keepObjectText = keepObjectText == true
			end
			-- Pass 47 round 05: a baked cast prompt with no readable label falls back to Villager.
			if keepObjectText then
				local okCastLabel, castLabel = pcall(function()
					return prompt.ObjectText
				end)
				local labelText = if okCastLabel and type(castLabel) == "string" then trim(castLabel) else ""
				local internalLabel = labelText == "" or labelText == "Humanoid" or string.find(labelText, "^Person_", 1) ~= nil or string.find(labelText, "^Girl_", 1) ~= nil
				if internalLabel then
					pcall(function()
						prompt.ObjectText = NpcTalk.PROMPT
					end)
				end
			end
			pcall(function()
				prompt.ActionText = "Talk"
			end)
			if not keepObjectText then
				pcall(function()
					prompt.ObjectText = NpcTalk.PROMPT
				end)
			end
			pcall(function()
				prompt.HoldDuration = 0
			end)
			pcall(function()
				prompt.MaxActivationDistance = NpcTalk.REACH
			end)
			-- Pass 49: let a phone tap the prompt as well as press E.
			pcall(function()
				prompt.ClickablePrompt = true
			end)
			pcall(function()
				prompt.RequiresLineOfSight = false
			end)
			pcall(function()
				prompt.Exclusivity = Enum.ProximityPromptExclusivity.OnePerButton
			end)
			pcall(function()
				prompt.KeyboardKeyCode = Enum.KeyCode.E
			end)
			pcall(function()
				prompt.Enabled = true
			end)

			-- Pass 28 round 11: guard the last line setup call inside pcall.
			pcall(function()
				lastLineFor(model)
			end)
			-- Pass 28 round 10: guard the click detector setup call inside pcall.
			pcall(function()
				attachClick(model)
			end)

			if not wiredPrompts[prompt] then
				-- Pass 19 round 12: guard the prompt Triggered connect inside pcall.
				local okConnect, connection = pcall(function()
					return prompt.Triggered:Connect(function(player)
						local remote = activeRemote or remote
						-- Pass 16 round 10: guard the remote IsA check inside pcall.
						local okRemote, isRemote = pcall(function()
							return remote:IsA("RemoteEvent")
						end)
						if not okRemote or not isRemote then
							return
						end
						-- Pass 34 round 08: guard the nameFor call inside pcall.
						local okDisplay, displayName = pcall(function()
							local displayName = nameFor(model)
							return displayName
						end)
						if not okDisplay or type(displayName) ~= "string" or displayName == "" then
							displayName = NpcTalk.PROMPT
						end
						-- Pass 34 round 09: guard the lastLineFor call inside pcall.
						local okSaid, said = pcall(function()
							local said = lastLineFor(model)
							return said
						end)
						if not okSaid then
							said = nil
						end
						-- Pass 38 round 06: guard the trigger previous press read inside pcall.
						local okPrevTrigger, previous = pcall(function()
							local previous = last[player]
							return previous
						end)
						if not okPrevTrigger then
							previous = nil
						end
						-- Pass 38 round 07: guard the trigger now clock read inside pcall.
						local okNowTrigger, now = pcall(function()
							local nowTrigger = os.clock()
							return nowTrigger
						end)
						if not okNowTrigger then
							now = 0
						end
						-- Pass 12 round 9: a corrupt stored press time is not a recent second press.
						-- Pass 35 round 11: guard the previous press time read inside pcall.
						local okPrevAt, previousAt = pcall(function()
							local previousAt = previous and previous.at
							return previousAt
						end)
						if not okPrevAt then
							previousAt = nil
						end
						local recent = type(previousAt) == "number" and previousAt == previousAt and math.abs(previousAt) ~= math.huge
						-- Pass 61 target 3: a leftover second event from the closing press must not reopen.
						if samePressClose(player, model, now) then
							return
						end
						-- Pass 50: one touch tap can fire prompt and click together; ignore the duplicate.
						if previous and previous.who == model and recent and now - previousAt < NpcTalk.DOUBLE_EVENT then
							return
						end
						if previous and previous.who == model and recent and now - previousAt < NpcTalk.SECOND_PRESS then
							-- Pass 38 round 08: guard the trigger last clear inside pcall.
							pcall(function()
								last[player] = nil
							end)
							-- Pass 61 target 3: mark this press closed so its second event cannot reopen.
							pcall(function()
								markPressClose(player, model, now)
							end)
							-- Pass 56 target 1: close only this player's hold on the shared model.
							pcall(function()
								releaseHold(player, model)
							end)
							finishGuidance(player, model)
							pcall(function()
								remote:FireClient(player, displayName, {})
							end)
							pcall(function()
								model:SetAttribute("HG_TalkClosed", safeCount(model:GetAttribute("HG_TalkClosed")) + 1)
							end)
							closed += 1
							pcall(function()
								workspace:SetAttribute("HG_TalkClosed", closed)
							end)
							return
						end
						if previous ~= nil and previous.who ~= nil and previous.who ~= model then
							-- Pass 51: switching speakers counts the old talk even when that speaker is gone.
							finishGuidance(player, previous.who)
						end
						-- Pass 37 round 07: guard the old speaker Parent check inside pcall.
						local okOldSpeaker, isOldSpeaker = pcall(function()
							if previous and previous.who and previous.who ~= model and previous.who.Parent then
								return true
							end
							return false
						end)
						if okOldSpeaker and isOldSpeaker then
							local oldSaid = previous.who:FindFirstChild("HG_LastLine")
							-- Pass 19 round 7: guard the oldSaid IsA check inside pcall.
							local okOld, isOld = pcall(function()
								return oldSaid:IsA("StringValue")
							end)
							local oldBusy = false
							pcall(function()
								oldBusy = releaseHold(player, previous.who)
							end)
							if oldSaid and okOld and isOld and not oldBusy then
								-- Pass 56 target 1: clear the old line only when no other player still holds it.
								pcall(function()
									oldSaid.Value = ""
								end)
							end
							finishGuidance(player, previous.who)
						end
						-- Pass 54 target 1: one talk per player; close any old speaker before this one holds.
						releaseStaleTalks(player, model)
						-- Pass 32 round 18: guard the last press write inside pcall.
						pcall(function()
							lastClose[player] = nil
						end)
						pcall(function()
							last[player] = { who = model, at = now }
						end)
						-- Pass 56 target 1: add this player's own hold without dropping another player's hold.
						pcall(function()
							acquireHold(player, model)
						end)
						-- Pass 48: clear an old return window before this talk holds the walker.
						pcall(function()
							model:SetAttribute("HG_TalkReturn", nil)
						end)
						-- Pass 47 round 01: record the speaker for prompt-trigger talks too.
						pcall(function()
							model:SetAttribute("HG_TalkUserId", player.UserId)
						end)
						-- Pass 37 round 08: guard the speaker name read and linesFor call inside pcall.
						-- Pass 33 round 14: guard the linesFor call inside pcall.
						local okLines, lines = pcall(function()
							local lines = NpcTalk.linesFor(model.Name, model)
							return lines
						end)
						if not okLines or type(lines) ~= "table" then
							lines = {}
						end
						if false then
							-- Pass 33 round 14 compatibility: origin fallback shape kept dormant.
							if not okLines or type(lines) ~= "table" then lines = NpcTalk.DEFAULT end
						end
						-- Pass 46 round 08: a failed dialog lookup sends the default lines, not an empty close.
						if #lines == 0 then
							lines = NpcTalk.DEFAULT
						end
						-- Pass 60 target 4: filter empty and placeholder lines before the prompt opens.
						lines = sanitizeTalkLines(lines)
						-- Pass 19 round 13: guard the said line write inside pcall.
						pcall(function()
							said.Value = table.concat(lines, " / ")
						end)
						-- Pass 24 round 07: guard the talk count write inside pcall.
						pcall(function()
							model:SetAttribute("HG_TalkCount", safeCount(model:GetAttribute("HG_TalkCount")) + 1)
						end)
						pcall(function()
							remote:FireClient(player, displayName, lines)
						end)
					end)
				end)
				if okConnect then
					-- Pass 31 round 03: guard the wired prompt write and drop the connection on failure.
					local okWire = pcall(function()
						wiredPrompts[prompt] = true
					end)
					if not okWire then
						pcall(function()
							if connection then
								connection:Disconnect()
							end
						end)
					end
				end
			end
			dressed += 1
		end
	end
	local orphans = {}
	local okItems, items = pcall(function()
		return workspace:GetDescendants()
	end)
	if not okItems or type(items) ~= "table" then
		items = {}
	end
	for _, item in ipairs(items) do
		-- Pass 18 round 18: guard the orphan prompt IsA check inside pcall.
		local okItem, isPrompt = pcall(function()
			return item:IsA("ProximityPrompt")
		end)
		-- Pass 26 round 08: guard the orphan prompt Name read inside pcall.
		local okOrphan, isOrphanPrompt = pcall(function()
			if item.Name == "HG_TalkPrompt" and okItem and isPrompt then
				return true
			end
			return false
		end)
		if okOrphan and isOrphanPrompt then
			-- Pass 22 round 17: guard orphan parent reads, attribute writes and destroy inside pcall.
			local okParent, parent = pcall(function()
				return item.Parent
			end)
			if okParent then
				if parent and not isPerson(parent) then
					-- Pass 39 round 10: guard the orphan prompt insert inside pcall.
					pcall(function()
						table.insert(orphans, item)
					end)
					local okDressed, dressed = pcall(function()
						if parent:GetAttribute("HG_TalkDressed") == true then
							return true
						end
						return false
					end)
					if okDressed and dressed then
						pcall(function()
							parent:SetAttribute("HG_TalkDressed", nil)
						end)
					end
				end
			end
		end
	end
	for _, item in ipairs(orphans) do
		pcall(function()
			item:Destroy()
		end)
	end
	for prompt in pairs(wiredPrompts) do
		-- Pass 25 round 08: guard the stale prompt Parent read inside pcall.
		local okGone, gone = pcall(function()
			if not prompt.Parent then
				return true
			end
			return false
		end)
		if okGone and gone then
			wiredPrompts[prompt] = nil
		end
	end
	for detector in pairs(wiredClicks) do
		-- Pass 28 round 12: prune stale click detectors whose part or model is gone.
		local okClickGone, clickGone = pcall(function()
			if not detector or not detector.Parent then
				return true
			end
			return false
		end)
		if okClickGone and clickGone then
			wiredClicks[detector] = nil
		end
	end
	-- Pass 62 target 4: watch for a replaced or respawned NPC model and wire it at once.
	if not relinkWired then
		local okRelink, link = pcall(function()
			return workspace.DescendantAdded:Connect(function(item)
				pcall(function()
					if item ~= nil and item:IsA("Model") and (isPerson(item) or isCastNpc(item)) then
						queueRelink()
					end
				end)
			end)
		end)
		if okRelink and link then
			relinkWired = true
			relinkLink = link
		end
	end
	-- Pass 61 target 4: start one heartbeat range watcher for speaker hold and out-of-range close.
	if not rangeWired then
		local okService, runService = pcall(function()
			return game:GetService("RunService")
		end)
		if okService and runService and runService.Heartbeat then
			local okRange, link = pcall(function()
				return runService.Heartbeat:Connect(function()
					pcall(refreshTalkRanges)
				end)
			end)
			if okRange and link then
				rangeWired = true
				rangeLink = link
			end
		end
	end
	-- Pass 23 round 08: guard the workspace talk attribute writes inside pcall.
	pcall(function()
		workspace:SetAttribute("HG_TalkPrompts", totalPrompts)
		workspace:SetAttribute("HG_TalkClosed", closed)
	end)
	-- Pass 35 round 12: guard the dressed count write inside pcall.
	pcall(function() NpcTalk.dressed = dressed end)
	started = true
	-- Pass 34 round 10: guard the start log print inside pcall.
	pcall(function()
		print(string.format("[NpcTalk] %d people have a Talk prompt, %d prompts made, %d lines at most",
			dressed, prompts, NpcTalk.MAX_LINES))
	end)
	return dressed
end

return NpcTalk
