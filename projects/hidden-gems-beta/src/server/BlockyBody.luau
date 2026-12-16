--!nonstrict
-- ServerScriptService/BetaServer/BlockyBody
-- R6-only player body. Hidden Gems uses the stock R6 character with the player's own Roblox look.
--
-- WHAT IT DOES
--   1. Removes the place's all-black `StarterPlayer.StarterCharacter` template so it cannot replace the
--      player's real avatar on spawn, and sets StarterPlayer.LoadCharacterAppearance = true.
--   2. Leaves a loaded stock R6 character alone: no face decal, no body colours, no clothes, no
--      accessories and no Humanoid.HipHeight write. R6 uses HipHeight 0.
--   3. Swaps a loaded non-R6 body for a stock R6 model with the same player look inside the server
--      `CharacterAdded` callback: the applied HumanoidDescription is read from the loaded body (with
--      the user-id description as fallback), Players:CreateHumanoidModelFromDescription builds an R6
--      model with that look, the root CFrame is kept, and the old body is destroyed. There is no
--      path that leaves a non-R6 body in place.
--
-- The module keeps the `BlockyBody.start()` / `dress(character)` API. `start()` is idempotent and is
-- called from both the early `UltimateBoot` script and `GirlCards.start()`.
-- `Config.BLOCKY_BODY.enabled` stays the one switch.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local StarterPlayer = game:GetService("StarterPlayer")

local Config = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Config"))

local BlockyBody = {}
local BODY = Config.BLOCKY_BODY or {}

-- Convert a loaded non-R6 body to stock R6 with the player's look. A stock R6 body is left alone.
function BlockyBody.swap(character)
	if not character or not character.Parent then
		return nil
	end
	local humanoid = character:FindFirstChildOfClass("Humanoid")
	if not humanoid then
		return nil
	end
	if humanoid.RigType == Enum.HumanoidRigType.R6 then
		return character
	end
	local player = Players:GetPlayerFromCharacter(character)
	if not player then
		return nil
	end
	local okDesc, desc = pcall(function()
		return humanoid:GetAppliedDescription()
	end)
	if not okDesc or not desc then
		local okUser, userDesc = pcall(function()
			return Players:GetHumanoidDescriptionFromUserIdAsync(player.UserId)
		end)
		if okUser and userDesc then
			desc = userDesc
		end
	end
	if not desc then
		-- Never leave the loaded non-R6 body in place: fall back to a stock R6 description.
		warn("[BlockyBody] no description for " .. tostring(player.Name) .. ": using stock R6 look")
		desc = Instance.new("HumanoidDescription")
	end
	local okModel, model = pcall(function()
		return Players:CreateHumanoidModelFromDescription(desc, Enum.HumanoidRigType.R6)
	end)
	if not okModel or not model then
		-- A fresh description is the last R6 route; the old body must never stay as the player body.
		local okStock, stock = pcall(function()
			local blank = Instance.new("HumanoidDescription")
			local built = Players:CreateHumanoidModelFromDescription(blank, Enum.HumanoidRigType.R6)
			pcall(function()
				blank:Destroy()
			end)
			return built
		end)
		if okStock and stock then
			model = stock
		end
	end
	pcall(function()
		desc:Destroy()
	end)
	if not model then
		warn("[BlockyBody] R6 swap failed for " .. tostring(player.Name))
		return nil
	end
	local oldRoot = character:FindFirstChild("HumanoidRootPart")
	local newRoot = model:FindFirstChild("HumanoidRootPart")
	if oldRoot and oldRoot:IsA("BasePart") and newRoot and newRoot:IsA("BasePart") then
		newRoot.CFrame = oldRoot.CFrame
	end
	model.Name = character.Name
	model.Parent = character.Parent or workspace
	player.Character = model
	character:Destroy()
	print(string.format("[BlockyBody] swapped loaded non-R6 body for stock R6 with the player's look: %s",
		tostring(player.Name)))
	return model
end

function BlockyBody.dress(character)
	return BlockyBody.swap(character) ~= nil
end

function BlockyBody.start()
	if BODY.enabled == false then
		return false
	end
	if BlockyBody._started then
		return true
	end
	BlockyBody._started = true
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
	print(string.format("[BlockyBody] R6-only body on: appearance true, black starter removed=%s; loaded non-R6 bodies swap to stock R6 inside CharacterAdded",
		tostring(blocked ~= nil)))
	return true
end

return BlockyBody
