--!nonstrict
-- ServerScriptService/BetaServer/NpcTalk
-- Pass 147: one voice for the people of Wellmouth, in short lines.
-- NPC pass 1: every person is the classic R6 rig from People.luau (`Person_<role>`), and the two
-- card-only Dep Well girls in `DeepWellGirls` stay out of the talk list. This module ADDS one
-- prompt and one remote and nothing else: no part is moved, made or deleted.
--
-- The owner's rule: no wall of text. One press shows at most THREE short lines, each at most 46 letters.
-- A second press on the same person within 12 s sends an empty list, which is the "…" press that closes the
-- box. Nothing here shows a fifth page of lore.
--
-- NPC pass 1: the prompt is generic ("Villager"), never the name. The name is revealed only in
-- the talk box after the player talks. When the client closes the box by hand, it sends "closed"
-- on the same remote so the next press opens fresh lines instead of only closing.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local NpcTalk = {}

NpcTalk.REMOTE = "HG_Talk"
NpcTalk.REACH = 10
NpcTalk.MAX_LINES = 3
NpcTalk.MAX_LINE = 46
NpcTalk.SECOND_PRESS = 12
NpcTalk.PROMPT = "Villager"
-- Set by start, read by a second start's guard; declared here so the table shape is complete.
NpcTalk.dressed = 0

-- One to three short lines a role. The first role word in the model name picks the lines.
NpcTalk.LINES = {
	smith = { "Iron wants a slow hand.", "Swing fast and you lose the edge." },
	shopkeeper = { "Good ore buys good gear.", "Bring me a core and we will talk." },
	queue = { "We wait our turn.", "The board calls us when it is ready." },
	well_keeper = { "The well is deep.", "The water is cold. Do not lean too far." },
	sweeper = { "Dust everywhere.", "It hides the shine in the seams." },
	sitter = { "Sit a while.", "The sun on these stones is worth it." },
	walker = { "I walk the ring twice a day.", "It keeps my knees honest." },
	miner = { "Every seam has a grain.", "Find it and the core comes free.", "The dark ones fight back." },
	fighter = { "Guard your back in the dark.", "The bats do not ask first." },
}

NpcTalk.DEFAULT = { "Morning.", "Mind the seams on the way down." }

-- The order a name is matched in, so a name that holds two role words always picks the same one.
local ROLE_ORDER = { "smith", "shopkeeper", "queue", "well_keeper", "sweeper", "sitter", "walker", "miner", "fighter" }

-- The lines for a person. Every line is cut at MAX_LINE and there are never more than MAX_LINES.
function NpcTalk.linesFor(name: string): { string }
	if type(name) ~= "string" then
		name = ""
	end
	local lower = string.lower(name)
	local chosen = NpcTalk.DEFAULT
	for _, role in ipairs(ROLE_ORDER) do
		if string.find(lower, role, 1, true) then
			local lines = NpcTalk.LINES[role]
			if lines then
				chosen = lines
				break
			end
		end
	end
	local out = {}
	for index = 1, math.min(#chosen, NpcTalk.MAX_LINES) do
		local line = tostring(chosen[index])
		if #line > NpcTalk.MAX_LINE then
			line = string.sub(line, 1, NpcTalk.MAX_LINE - 1) .. "."
		end
		out[index] = line
	end
	return out
end

-- The people: a model with a Humanoid that is not a player's character. The two Deep Well
-- "Girl_" models are built before GirlCards hides them and show as cards only, so they get no
-- invisible talk prompt.
local function isPerson(model): boolean
	if not model:IsA("Model") or not model:FindFirstChildOfClass("Humanoid") then
		return false
	end
	if string.sub(model.Name, 1, 5) == "Girl_" then
		return false
	end
	local parent = model.Parent
	while parent do
		if parent.Name == "DeepWellGirls" then
			return false
		end
		parent = parent.Parent
	end
	return Players:GetPlayerFromCharacter(model) == nil
end

-- The real name to reveal in the talk box after the player presses Talk.
local function tidyName(value): string
	if type(value) ~= "string" then
		return ""
	end
	local trimmed = string.gsub(value, "^%s+", "")
	trimmed = string.gsub(trimmed, "%s+$", "")
	return trimmed
end

local function nameFor(model): string
	local name = tidyName(model:GetAttribute("PersonName"))
	if name ~= "" then
		return name
	end
	local humanoid = model:FindFirstChildOfClass("Humanoid")
	local displayName = tidyName(humanoid and humanoid.DisplayName or "")
	if displayName == "" or displayName == "Humanoid" or displayName == model.Name then
		displayName = string.gsub(model.Name, "^Person_", "")
		displayName = string.gsub(displayName, "^Girl_", "")
		displayName = string.gsub(displayName, "_", " ")
		displayName = tidyName(displayName)
	end
	if displayName == "" then
		return "Villager"
	end
	return displayName
end

local started = false

function NpcTalk.start()
	-- Pass 8 round 8: a second start must not stack another Triggered handler on each prompt.
	if started then
		return NpcTalk.dressed or 0
	end
	local remote = ReplicatedStorage:FindFirstChild(NpcTalk.REMOTE)
	if remote and not remote:IsA("RemoteEvent") then
		remote:Destroy()
		remote = nil
	end
	if not remote then
		remote = Instance.new("RemoteEvent")
		remote.Name = NpcTalk.REMOTE
		remote.Parent = ReplicatedStorage
	end

	local last = {}
	-- Pass 8 round 9: drop the per-player click memory when the player leaves.
	Players.PlayerRemoving:Connect(function(player)
		last[player] = nil
	end)
	-- NPC pass 1: a manual close on the client clears the click memory, so the next E press
	-- opens the lines again instead of landing on the "same person again" close branch.
	remote.OnServerEvent:Connect(function(player, action)
		if action == "closed" then
			last[player] = nil
		end
	end)
	local wired = setmetatable({}, { __mode = "k" })
	local dressed, prompts, closed = 0, 0, 0
	local function dressModel(model)
		if not isPerson(model) or wired[model] then
			return false
		end
		wired[model] = true
		model:SetAttribute("HG_TalkDressed", true)
		local prompt = model:FindFirstChild("HG_TalkPrompt")
		if prompt and not prompt:IsA("ProximityPrompt") then
			prompt:Destroy()
			prompt = nil
		end
		if not prompt then
			prompt = Instance.new("ProximityPrompt")
			prompt.Name = "HG_TalkPrompt"
			prompt.Parent = model
			prompts += 1
		end
		prompt.ActionText = "Talk"
		prompt.ObjectText = NpcTalk.PROMPT
		prompt.HoldDuration = 0
		prompt.MaxActivationDistance = NpcTalk.REACH
		prompt.RequiresLineOfSight = false
		prompt.KeyboardKeyCode = Enum.KeyCode.E
		prompt.Enabled = true
		local said = model:FindFirstChild("HG_LastLine")
		if said and not said:IsA("StringValue") then
			said:Destroy()
			said = nil
		end
		if not said then
			said = Instance.new("StringValue")
			said.Name = "HG_LastLine"
			said.Value = ""
			said.Parent = model
		end
		local lines = NpcTalk.linesFor(model.Name)
		local displayName = nameFor(model)
		prompt.Triggered:Connect(function(player)
			if remote:IsA("RemoteEvent") then
				-- the same person pressed again inside the window: the "…" press closes the box
				local previous = last[player]
				local now = os.clock()
				if previous and previous.who == model.Name and now - previous.at < NpcTalk.SECOND_PRESS then
					last[player] = nil
					remote:FireClient(player, model.Name, {})
					model:SetAttribute("HG_TalkClosed", (model:GetAttribute("HG_TalkClosed") or 0) + 1)
					closed += 1
					workspace:SetAttribute("HG_TalkClosed", closed)
					return
				end
				last[player] = { who = model.Name, at = now }
				said.Value = table.concat(lines, " / ")
				model:SetAttribute("HG_TalkCount", (model:GetAttribute("HG_TalkCount") or 0) + 1)
				remote:FireClient(player, displayName, lines)
			end
		end)
		dressed += 1
		return true
	end
	for _, model in ipairs(workspace:GetDescendants()) do
		dressModel(model)
	end
	-- Pass 9 round 3: a person model added after start gets the same prompt and handler.
	workspace.DescendantAdded:Connect(function(part)
		local model = if part:IsA("Model") then part else part.Parent
		if model and dressModel(model) then
			workspace:SetAttribute("HG_TalkPrompts", prompts)
			workspace:SetAttribute("HG_TalkClosed", closed)
			NpcTalk.dressed = dressed
		end
	end)
	workspace:SetAttribute("HG_TalkPrompts", prompts)
	workspace:SetAttribute("HG_TalkClosed", closed)
	NpcTalk.dressed = dressed
	started = true
	print(string.format("[NpcTalk] %d people have a Talk prompt, %d prompts made, %d lines at most",
		dressed, prompts, NpcTalk.MAX_LINES))
	return dressed
end

return NpcTalk
