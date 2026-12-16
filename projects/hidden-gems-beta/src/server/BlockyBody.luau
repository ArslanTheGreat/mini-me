--!nonstrict
-- ServerScriptService/BetaServer/BlockyBody
-- R6 only, forced in code so the game does not depend on the Studio Avatar Settings rig type.
--
-- WHAT IT DOES
--   1. Removes the place's all-black `StarterPlayer.StarterCharacter` template so it cannot replace the
--      player's real avatar on spawn.
--   2. Sets `StarterPlayer.LoadCharacterAppearance = true` so the platform loads the player's own look.
--   3. When a spawned character is not R6 (R15), it is swapped at once for a stock six-part R6 rig built
--      from the player's own HumanoidDescription: body colours, shirt, pants, head and the hats the R6
--      rig can wear. `Players:GetHumanoidDescriptionFromUserId` + `CreateHumanoidModelFromDescription`
--      with `Enum.HumanoidRigType.R6` is the R6 morph (MorphToR6 is a universe setting, not a function
--      in this place). The R6 rig spawns at the old root's CFrame and the R15 model is removed.
--   4. Keeps the R6 right arm available for our pickaxe grip (`Pickaxe.luau` welds `HGGrip` to `Right Arm`);
--      R6 has no `RightHand` and does not use `RightGripAttachment`.
--   5. Leaves a stock R6 rig alone: no face or body writes, no clothes edit and no `Humanoid.HipHeight`
--      write. R6 uses HipHeight 0; the old R15 value 2.0 would float the avatar.
--
-- The module keeps the `BlockyBody.start()` / `dress(character)` API so the existing server boot in
-- `GirlCards.start()` needs no change. `Config.BLOCKY_BODY.enabled` stays the one switch.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local StarterPlayer = game:GetService("StarterPlayer")

local Config = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Config"))

local BlockyBody = {}
local BODY = Config.BLOCKY_BODY or {}
local swapping = {}
local watching = {}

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

-- Swap an R15 character for a stock R6 rig carrying the player's own HumanoidDescription.
local function swapToR6(player, oldCharacter)
	if not player or not oldCharacter or swapping[player] then
		return false
	end
	swapping[player] = true
	local ok, swapped = pcall(function()
		local description = Players:GetHumanoidDescriptionFromUserId(player.UserId)
		local model = Players:CreateHumanoidModelFromDescription(description, Enum.HumanoidRigType.R6)
		if not model then
			return false
		end
		local humanoid = model:FindFirstChildOfClass("Humanoid")
		if not humanoid or humanoid.RigType ~= Enum.HumanoidRigType.R6 then
			model:Destroy()
			return false
		end
		if not humanoid:FindFirstChildOfClass("Animator") then
			local animator = Instance.new("Animator")
			animator.Parent = humanoid
		end
		-- Keep character scripts the platform gave the player (for example Animate).
		for _, child in ipairs(oldCharacter:GetChildren()) do
			if (child:IsA("LocalScript") or child:IsA("Script")) and not model:FindFirstChild(child.Name) then
				local copy = child:Clone()
				if copy:IsA("LocalScript") then
					copy.Disabled = false
				end
				copy.Parent = model
			end
		end
		local oldRoot = oldCharacter:FindFirstChild("HumanoidRootPart")
		if oldRoot then
			model:PivotTo(oldRoot.CFrame)
		end
		model.Name = player.Name
		model.Parent = workspace
		player.Character = model
		if oldCharacter ~= model then
			oldCharacter:Destroy()
		end
		local hats = 0
		for _, item in ipairs(model:GetChildren()) do
			if item:IsA("Accessory") then
				hats += 1
			end
		end
		print(string.format("[BlockyBody] swapped %s from R15 to stock R6 with the player's HumanoidDescription (accessories=%d)",
			player.Name, hats))
		return true
	end)
	swapping[player] = nil
	if not ok then
		warn("[BlockyBody] R6 swap failed: " .. tostring(swapped))
		return false
	end
	return swapped == true
end

function BlockyBody.forceR6(player, character)
	if not player or not character or not character.Parent then
		return false
	end
	if swapping[player] then
		return false
	end
	local humanoid = character:FindFirstChildOfClass("Humanoid")
	if not humanoid then
		return false
	end
	if humanoid.RigType ~= Enum.HumanoidRigType.R6 then
		return swapToR6(player, character)
	end
	if watching[character] then
		return false
	end
	-- The platform can load the player's R15 appearance a few seconds after spawn. Watch a short window
	-- and swap the moment the rig is not R6.
	watching[character] = true
	task.spawn(function()
		local deadline = os.clock() + 12
		while os.clock() < deadline and player.Parent == Players do
			local current = player.Character
			if current ~= character or not current.Parent then
				break
			end
			local h = current:FindFirstChildOfClass("Humanoid")
			if not h then
				break
			end
			if h.RigType ~= Enum.HumanoidRigType.R6 then
				swapToR6(player, current)
				break
			end
			task.wait(0.15)
		end
		watching[character] = nil
	end)
	return false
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
			BlockyBody.forceR6(player, character)
		end)
		if player.Character then
			BlockyBody.dress(player.Character)
			BlockyBody.forceR6(player, player.Character)
		end
	end
	for _, player in ipairs(Players:GetPlayers()) do
		hook(player)
	end
	Players.PlayerAdded:Connect(hook)
	print(string.format("[BlockyBody] R6 only forced in code: appearance true, black starter removed=%s; R15 swaps to stock R6 with the player's HumanoidDescription",
		tostring(blocked ~= nil)))
	return true
end

return BlockyBody
