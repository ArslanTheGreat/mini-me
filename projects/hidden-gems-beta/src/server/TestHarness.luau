--!nonstrict
-- ServerScriptService/BetaServer/TestHarness
-- Pass 103: the walk tests were worthless because the test character spawned dead.
-- Cause: the character rig in this Studio session comes up with no Motor6D joints, so the Humanoid finds no
-- neck about a second after spawn and kills itself: state Dead, Health 0, and Health can never be set back
-- because a Dead Humanoid drops it straight to 0 again.
-- Fix: turn RequiresNeck off on the character as soon as it appears, then set Health. Studio only, so a live
-- player is never touched by test code.

local Players = game:GetService("Players")
local RunService = game:GetService("RunService")

local Harness = {}

local fixed = 0

function Harness.fix(char)
	if typeof(char) ~= "Instance" then
		return nil
	end
	local h = char and char:FindFirstChildOfClass("Humanoid")
	if not h then
		return nil
	end
	h.RequiresNeck = false
	if h.MaxHealth < 100 then
		h.MaxHealth = 100
	end
	if h.Health <= 0 then
		h.Health = h.MaxHealth
	end
	fixed += 1
	print(string.format("[Harness] %s: RequiresNeck off, joints %d, hp %.0f state %s",
		char.Name, #char:GetDescendants(), h.Health, tostring(h:GetState())))
	return h
end

function Harness.start()
	if not RunService:IsStudio() then
		print("[Harness] not Studio, off")
		return
	end
	local function watch(player)
		if typeof(player) ~= "Instance" then
			return
		end
		if player.Character then
			task.defer(Harness.fix, player.Character)
		end
		player.CharacterAdded:Connect(function(char)
			task.defer(Harness.fix, char)
		end)
	end
	for _, p in ipairs(Players:GetPlayers()) do
		watch(p)
	end
	Players.PlayerAdded:Connect(watch)
	print("[Harness] test characters get RequiresNeck off, so health stays up")
end

return Harness
