-- ServerScriptService/NeckGuard
-- Pass 106: a fresh character lost 100 health about 1.2 seconds after spawn and died, standing still, at
-- both spawn points. Cause: this rig comes up with no Motor6D joints and no Neck part, so with
-- Humanoid.RequiresNeck at its default true the Humanoid gives up on the neck, goes Dead, and a Dead
-- Humanoid keeps dropping Health back to 0. Raised health survived because it outran the same check.
-- Fix: turn RequiresNeck off on every character as soon as it appears, and stand it back up if the
-- check already ran. It only skips a test that needs a joint this rig never has, so a normal rig is
-- unaffected. This is its own Script on purpose: Boot runs out of execution time inside VillageCavern,
-- so nothing appended to the end of Boot can be trusted to run.

local Players = game:GetService("Players")

local applied = 0

local function guard(char)
	local h = char and (char:FindFirstChildOfClass("Humanoid") or char:WaitForChild("Humanoid", 5))
	if not h then
		return
	end
	if h.RequiresNeck then
		h.RequiresNeck = false
	end
	if h.Health <= 0 then
		h.Health = h.MaxHealth
	end
	applied += 1
	print(string.format("[NeckGuard] %s: RequiresNeck off, hp %.0f, state %s", char.Name, h.Health, tostring(h:GetState())))
end

local function watch(player)
	player.CharacterAdded:Connect(function(char)
		task.spawn(guard, char)
	end)
	if player.Character then
		task.spawn(guard, player.Character)
	end
end

Players.PlayerAdded:Connect(watch)
for _, player in ipairs(Players:GetPlayers()) do
	watch(player)
end

print("[NeckGuard] on. characters guarded so far: " .. applied)