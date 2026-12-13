--!nonstrict
-- ServerScriptService/BetaServer/NpcTalk
-- Pass 146: one voice for the people of Wellmouth.
--
-- Every person in the build is the standard R15 rig with a Humanoid (`People.luau` names them `Person_<role>`
-- and `Girl_<role>`). This module ADDS a prompt to each one and one remote, and nothing else: no part is
-- moved, made or deleted. A player walks up, holds for no time at all, and the server sends ONE short line
-- for that person. The client's `TalkBox` is the only thing that draws it.
--
-- Short lines only: every line here is under 92 letters, and a line is picked by the person's role, so the
-- smith talks about iron and the well keeper talks about water.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local NpcTalk = {}

NpcTalk.REMOTE = "HG_Talk"
NpcTalk.REACH = 10

-- One short line a role. First word of the role in the model name picks the line.
NpcTalk.LINES = {
	smith = "Iron wants a slow hand. Swing too fast and you lose the edge.",
	shopkeeper = "Good ore buys good gear. Bring me a core and we will talk.",
	queue = "We wait our turn. The board will call us when it is ready.",
	well_keeper = "The well is deep and the water is cold. Do not lean too far.",
	sweeper = "Dust everywhere. It gets into the seams and hides the shine.",
	sitter = "Sit a while. The sun on these stones is worth the wait.",
	walker = "I walk the ring twice a day. It keeps my knees honest.",
	miner = "Every seam has a grain. Find it and the core comes free.",
	fighter = "Guard your back in the dark. The bats do not ask first.",
}

local function lineFor(name: string): string
	local lower = string.lower(name)
	for role, line in pairs(NpcTalk.LINES) do
		if string.find(lower, role, 1, true) then
			return line
		end
	end
	return "Morning. Mind the seams on the way down."
end

-- The people: a model with a Humanoid that is not a player's character.
local function isPerson(model): boolean
	if not model:IsA("Model") or not model:FindFirstChildOfClass("Humanoid") then
		return false
	end
	return Players:GetPlayerFromCharacter(model) == nil
end

function NpcTalk.start()
	local remote = ReplicatedStorage:FindFirstChild(NpcTalk.REMOTE)
	if not remote then
		remote = Instance.new("RemoteEvent")
		remote.Name = NpcTalk.REMOTE
		remote.Parent = ReplicatedStorage
	end

	local dressed, prompts = 0, 0
	for _, model in ipairs(workspace:GetDescendants()) do
		if isPerson(model) then
			local prompt = model:FindFirstChild("HG_TalkPrompt")
			if not prompt then
				prompt = Instance.new("ProximityPrompt")
				prompt.Name = "HG_TalkPrompt"
				prompt.ActionText = "Talk"
				prompt.ObjectText = model.Name
				prompt.HoldDuration = 0
				prompt.MaxActivationDistance = NpcTalk.REACH
				prompt.RequiresLineOfSight = false
				prompt.KeyboardKeyCode = Enum.KeyCode.E
				prompt.Parent = model
				prompts += 1
			end
			local said = model:FindFirstChild("HG_LastLine")
			if not said then
				said = Instance.new("StringValue")
				said.Name = "HG_LastLine"
				said.Value = ""
				said.Parent = model
			end
			local line = lineFor(model.Name)
			prompt.Triggered:Connect(function(player)
				said.Value = line
				model:SetAttribute("HG_TalkCount", (model:GetAttribute("HG_TalkCount") or 0) + 1)
				if remote:IsA("RemoteEvent") then
					remote:FireClient(player, model.Name, line)
				end
				print(string.format("[NpcTalk] %s said one line to %s", model.Name, player.Name))
			end)
			dressed += 1
		end
	end
	workspace:SetAttribute("HG_TalkPrompts", prompts)
	print(string.format("[NpcTalk] %d people have a Talk prompt, %d prompts made", dressed, prompts))
	return dressed
end

return NpcTalk
