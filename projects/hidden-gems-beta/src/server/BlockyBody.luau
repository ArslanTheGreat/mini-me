--!nonstrict
-- ServerScriptService/BetaServer/BlockyBody
-- R6 only for every player character. The place ships a real R6 `StarterPlayer.StarterCharacter` rig, and it
-- stays there: every spawn and respawn clones it, so the player is R6 from the first frame and no R15 player
-- character is ever created or shown.
--
-- WHAT IT DOES
--   1. Keeps the real R6 `StarterPlayer.StarterCharacter` rig in place. It is not destroyed and no spawn is
--      forced through `LoadCharacter()`.
--   2. Sets `StarterPlayer.LoadCharacterAppearance = false` so the platform never writes its own appearance
--      over the rig or replaces it.
--   3. On `Player.CharacterAdded` (server) applies the player's own HumanoidDescription - shirt, pants, body
--      colours and the hats the R6 rig can wear - to the R6 rig with `Humanoid:ApplyDescription`. If that call
--      fails, the character is rebuilt as a stock R6 model from the same description
--      (`Players:GetHumanoidDescriptionFromUserId` + `Players:CreateHumanoidModelFromDescription` with
--      `Enum.HumanoidRigType.R6`), still R6 to R6. A non-R6 character is swapped the same way at once, inside
--      `CharacterAdded` on the server.
--   4. Logs every character's rig type and part names, and logs any R15 player character it sees in Workspace.
--   5. Never writes `Humanoid.HipHeight`, face, body scale, clothes or gameplay values. R6 uses HipHeight 0.
--
-- The module keeps the `BlockyBody.start()` / `dress(character)` API so the existing server boot in
-- `GirlCards.start()` needs no change. `Config.BLOCKY_BODY.enabled` stays the one switch.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local StarterPlayer = game:GetService("StarterPlayer")

local Config = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Config"))

local BlockyBody = {}
local BODY = Config.BLOCKY_BODY or {}
local applying = {}
local rebuilding = {}

local R15_PARTS = {
	"UpperTorso", "LowerTorso",
	"LeftUpperArm", "LeftLowerArm", "LeftHand",
	"RightUpperArm", "RightLowerArm", "RightHand",
	"LeftUpperLeg", "LeftLowerLeg", "LeftFoot",
	"RightUpperLeg", "RightLowerLeg", "RightFoot",
}

local function partList(character)
	local names = {}
	for _, item in ipairs(character:GetChildren()) do
		if item:IsA("BasePart") then
			table.insert(names, item.Name)
		end
	end
	return names
end

local function r15PartList(character)
	local names = {}
	for _, name in ipairs(R15_PARTS) do
		local item = character:FindFirstChild(name)
		if item and item:IsA("BasePart") then
			table.insert(names, name)
		end
	end
	return names
end

local function accessoryCount(character)
	local hats = 0
	for _, item in ipairs(character:GetChildren()) do
		if item:IsA("Accessory") then
			hats += 1
		end
	end
	return hats
end

local function logCharacter(player, character)
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	local rig = if humanoid then tostring(humanoid.RigType) else "no Humanoid"
	local parts = partList(character)
	local r15 = r15PartList(character)
	print(string.format("[BlockyBody] character %s: rig=%s parts=%d[%s] r15parts=%s accessories=%d",
		player.Name, rig, #parts, table.concat(parts, "|"), if #r15 > 0 then table.concat(r15, "|") else "none",
		accessoryCount(character)))
end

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

-- Rebuild a character as a stock R6 rig carrying the player's own HumanoidDescription. R6 to R6 when the
-- ApplyDescription path fails, and R15 to R6 if a non-R6 character ever appears.
local function swapToR6(player, oldCharacter)
	if not player or not oldCharacter or rebuilding[oldCharacter] then
		return false
	end
	rebuilding[oldCharacter] = true
	local ok, swapped = pcall(function()
		local description = Players:GetHumanoidDescriptionFromUserId(player.UserId)
		if not description then
			return false
		end
		local model = Players:CreateHumanoidModelFromDescription(description, Enum.HumanoidRigType.R6)
		description:Destroy()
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
		print(string.format("[BlockyBody] rebuilt %s as a stock R6 rig from the player's HumanoidDescription (accessories=%d)",
			player.Name, accessoryCount(model)))
		logCharacter(player, model)
		return true
	end)
	rebuilding[oldCharacter] = nil
	if not ok then
		warn("[BlockyBody] R6 rebuild failed: " .. tostring(swapped))
		return false
	end
	return swapped == true
end

function BlockyBody.forceR6(player, character)
	if not player or not character or not character.Parent then
		return false
	end
	local humanoid = character:FindFirstChildOfClass("Humanoid")
	if not humanoid then
		return false
	end
	if humanoid.RigType ~= Enum.HumanoidRigType.R6 then
		local r15 = r15PartList(character)
		print(string.format("[BlockyBody] R15 player character seen in Workspace: %s rig=%s r15parts=%s - swapping to R6 now",
			player.Name, tostring(humanoid.RigType), if #r15 > 0 then table.concat(r15, "|") else "none"))
		return swapToR6(player, character)
	end
	return false
end

-- Apply the player's own look to the R6 rig in CharacterAdded on the server.
local function applyLook(player, character)
	if not player or not character then
		return false
	end
	local humanoid = character:FindFirstChildOfClass("Humanoid")
	if not humanoid then
		return false
	end
	if humanoid.RigType ~= Enum.HumanoidRigType.R6 then
		return BlockyBody.forceR6(player, character)
	end
	if applying[character] then
		return false
	end
	applying[character] = true
	local ok, result = pcall(function()
		local description = Players:GetHumanoidDescriptionFromUserId(player.UserId)
		if not description then
			return "no description"
		end
		local applied, err = pcall(function()
			humanoid:ApplyDescription(description)
		end)
		description:Destroy()
		if not applied then
			return "apply: " .. tostring(err)
		end
		return true
	end)
	applying[character] = nil
	if not ok or result ~= true then
		warn(string.format("[BlockyBody] ApplyDescription failed on %s (%s): rebuilding stock R6 from the description",
			player.Name, tostring(result)))
		return swapToR6(player, character)
	end
	logCharacter(player, character)
	return true
end

function BlockyBody.start()
	if BODY.enabled == false then
		return false
	end
	StarterPlayer.LoadCharacterAppearance = false
	local starter = StarterPlayer:FindFirstChild("StarterCharacter")
	local starterRig = "nil"
	if starter then
		local starterHumanoid = starter:FindFirstChildOfClass("Humanoid")
		starterRig = if starterHumanoid then tostring(starterHumanoid.RigType) else "no Humanoid"
	end
	local function onCharacter(player, character)
		local humanoid = character:FindFirstChildOfClass("Humanoid")
		if humanoid then
			humanoid:GetPropertyChangedSignal("RigType"):Connect(function()
				print(string.format("[BlockyBody] rig changed on %s: rig=%s", player.Name, tostring(humanoid.RigType)))
				if humanoid.RigType ~= Enum.HumanoidRigType.R6 and player.Character == character then
					BlockyBody.forceR6(player, character)
				end
			end)
		end
		BlockyBody.dress(character)
		if BlockyBody.forceR6(player, character) then
			return
		end
		applyLook(player, character)
	end
	local function hook(player)
		player.CharacterAdded:Connect(function(character)
			onCharacter(player, character)
		end)
		if player.Character then
			onCharacter(player, player.Character)
		end
	end
	for _, player in ipairs(Players:GetPlayers()) do
		hook(player)
	end
	Players.PlayerAdded:Connect(hook)
	-- Watcher: any non-R6 Humanoid that is a player character is logged the moment it enters Workspace.
	workspace.DescendantAdded:Connect(function(item)
		if not item:IsA("Humanoid") then
			return
		end
		local model = item.Parent
		if not model or not model:IsA("Model") then
			return
		end
		local player = Players:GetPlayerFromCharacter(model)
		if not player then
			for _, candidate in ipairs(Players:GetPlayers()) do
				if model.Name == candidate.Name then
					player = candidate
					break
				end
			end
		end
		if player and item.RigType ~= Enum.HumanoidRigType.R6 then
			local r15 = r15PartList(model)
			print(string.format("[BlockyBody] R15 model in Workspace: %s rig=%s r15parts=%s (watcher)",
				player.Name, tostring(item.RigType), if #r15 > 0 then table.concat(r15, "|") else "none"))
		end
	end)
	print(string.format("[BlockyBody] R6 only: StarterCharacter kept=%s rig=%s, LoadCharacterAppearance=false, look from each player's HumanoidDescription in CharacterAdded",
		tostring(starter ~= nil), starterRig))
	if starter and starterRig ~= tostring(Enum.HumanoidRigType.R6) then
		warn("[BlockyBody] StarterCharacter is not R6 (" .. starterRig .. "): R6 swap runs in CharacterAdded")
	end
	return true
end

return BlockyBody
