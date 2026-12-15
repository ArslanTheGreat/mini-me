--!nonstrict
-- ServerScriptService/BetaServer/BlockyBody
-- Pass 191 -> 15 Dec 2026: the real avatar guard. Hidden Gems uses the stock R6 character: the platform
-- spawns each player's own Roblox avatar in R6 with their body colours, shirt, pants and accessories.
--
-- WHAT IT DOES
--   1. Removes the place's all-black `StarterPlayer.StarterCharacter` template so it cannot replace the
--      player's real avatar on spawn.
--   2. Sets `StarterPlayer.LoadCharacterAppearance = true` so the platform loads the player's own look.
--   3. Leaves the stock R6 rig alone: no face decal, no body colours, no clothes, no accessories and no
--      `Humanoid.HipHeight` write. R6 uses HipHeight 0; the old R15 value 2.0 would float the avatar.
--   4. Keeps the R6 right arm available for our pickaxe grip (`Pickaxe.luau` welds `HGGrip` to `Right Arm`);
--      R6 has no `RightHand` and does not use `RightGripAttachment`.
--
-- The module keeps the `BlockyBody.start()` / `dress(character)` API so the existing server boot in
-- `GirlCards.start()` needs no change. `Config.BLOCKY_BODY.enabled` stays the one switch; true now means
-- "real avatar guard on".

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local StarterPlayer = game:GetService("StarterPlayer")

local Config = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Config"))

local BlockyBody = {}
local BODY = Config.BLOCKY_BODY or {}

-- The real avatar must stay the stock R6 rig. Do not write the body, face, clothes, colours or HipHeight here.
function BlockyBody.dress(character)
	if not character then
		return false
	end
	local humanoid = character:FindFirstChildOfClass("Humanoid")
	if not humanoid then
		return false
	end
	if humanoid.RigType ~= Enum.HumanoidRigType.R6 then
		return false
	end
	return true
end

function BlockyBody.start()
	if BODY.enabled == false then
		return false
	end
	StarterPlayer.LoadCharacterAppearance = true
	local blocked = StarterPlayer:FindFirstChild("StarterCharacter")
	if blocked then
		blocked:Destroy()
		-- A player already spawned from the removed template needs one fresh spawn to get their own avatar.
		for _, player in ipairs(Players:GetPlayers()) do
			if player.Character then
				task.spawn(function()
					if player.Parent == Players then
						pcall(function()
							player:LoadCharacter()
						end)
					end
				end)
			end
		end
	end
	local function hook(player)
		player.CharacterAdded:Connect(function(character)
			BlockyBody.dress(character)
		end)
		if player.Character then
			BlockyBody.dress(player.Character)
		end
	end
	for _, player in ipairs(Players:GetPlayers()) do
		hook(player)
	end
	Players.PlayerAdded:Connect(hook)
	print(string.format("[BlockyBody] real R6 avatar on: appearance true, black starter removed=%s; no face or body writes",
		tostring(blocked ~= nil)))
	return true
end

return BlockyBody
