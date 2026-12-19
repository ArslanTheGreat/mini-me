--!nonstrict
-- StarterPlayer/StarterPlayerScripts/BetaClient/GaleWind  [ModuleScript]
-- Client visual for Gale - Long Wind. Reuses the existing SprintWind burst visuals: this module only
-- turns the wind window on and off, and SprintWind's own emitters run at full strength for the 6.0 s.
-- Nothing is shown until the server fires. No new part, particle system, GUI, tint, overlay or camera write.

local Players = game:GetService("Players")

local player = Players.LocalPlayer

local Gale = {}

Gale.SECONDS = 6.0
Gale.JUMPS = 1
Gale.MAX_PARTS = 0
Gale.REUSE = "SprintWind"

local active = nil

function Gale.playing(): boolean
	return active ~= nil
end

local function stop()
	local state = active
	if not state then
		return
	end
	active = nil
	for _, link in ipairs(state.links) do
		pcall(function()
			link:Disconnect()
		end)
	end
	player:SetAttribute("HG_GaleVisualUntil", 0)
	player:SetAttribute("HG_GaleWindActive", false)
	player:SetAttribute("HG_GaleWindSeconds", 0)
	player:SetAttribute("HG_GaleAirJump", 0)
	player:SetAttribute("HG_GaleWindParts", 0)
end

-- payload.seconds is 6.0 from the contract. SprintWind reads HG_GaleVisualUntil and reuses its own emitters.
function Gale.play(payload: any): boolean
	payload = if type(payload) == "table" then payload else {} end
	local rawSeconds = payload.seconds; local seconds = if type(rawSeconds) == "number" or type(rawSeconds) == "string" then tonumber(rawSeconds) or Gale.SECONDS else Gale.SECONDS
	if not (seconds == seconds) or math.abs(seconds) == math.huge then return false end
	if seconds <= 0 then
		return false
	end
	local character = player.Character
	if character and typeof(character) ~= "Instance" then character = nil end
	local root = character and character:FindFirstChild("HumanoidRootPart")
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	if not root or not humanoid or type(humanoid.Health) ~= "number" or humanoid.Health ~= humanoid.Health or humanoid.Health <= 0 then
		return false
	end
	if math.abs(humanoid.Health) == math.huge then
		return false
	end
	if not root:IsA("BasePart") then return false end
	stop()
	local state = { links = {}, untilAt = os.clock() + seconds }
	active = state
	player:SetAttribute("HG_GaleWindActive", true)
	player:SetAttribute("HG_GaleVisualUntil", state.untilAt)
	player:SetAttribute("HG_GaleWindSeconds", seconds)
	player:SetAttribute("HG_GaleAirJump", Gale.JUMPS)
	player:SetAttribute("HG_GaleWindParts", Gale.MAX_PARTS)

	local function finish()
		if active ~= state then
			return
		end
		stop()
	end

	state.links[#state.links + 1] = humanoid.Died:Connect(finish)
	state.links[#state.links + 1] = player.CharacterRemoving:Connect(finish)
	task.delay(seconds, finish)
	print(string.format("[GaleWind] Long Wind on: %.1f s of SprintWind emitters, 0 new parts, extra air jump %d",
		seconds, Gale.JUMPS))
	return true
end

return Gale
