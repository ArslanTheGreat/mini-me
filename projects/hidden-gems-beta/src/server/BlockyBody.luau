--!nonstrict
-- ServerScriptService/BetaServer/BlockyBody
-- R6-only player body. Hidden Gems uses a real stock R6 `StarterCharacter` with the player's own
-- Roblox look copied onto it.
--
-- WHAT IT DOES
--   1. Sets `StarterPlayer.LoadCharacterAppearance = false` so the platform does not add a second
--      body or replace the R6 template; the place build ships a real stock R6 StarterCharacter, so
--      the first frame is already R6.
--   2. On every spawn and respawn (`CharacterAdded`), copies the player's look (shirt, pants, skin,
--      torso and accessories) from the player's HumanoidDescription onto the R6 body with
--      `Humanoid:ApplyDescription`. R6 uses HipHeight 0; this module never writes Humanoid.HipHeight.
--   3. Watches for a loaded non-R6 body (for example from an old saved place) and swaps it inside the
--      server `CharacterAdded` callback for stock R6 built from the same description:
--      `Players:CreateHumanoidModelFromDescription(desc, Enum.HumanoidRigType.R6)`, keeping the root
--      CFrame, setting `player.Character` and destroying the old body. There is no path that leaves
--      a non-R6 body as the player body.
--
-- The module keeps `BlockyBody.start()` / `dress(character)` API. `start()` is idempotent and is
-- called from both the early `UltimateBoot` script and `GirlCards.start()`.
-- `Config.BLOCKY_BODY.enabled` stays the one switch.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local StarterPlayer = game:GetService("StarterPlayer")

local Config = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Config"))

local BlockyBody = {}
local BODY = Config.BLOCKY_BODY or {}

-- The player's own look. Prefer the user-id description because LoadCharacterAppearance = false
-- does not load it automatically; fall back to the applied description, then a stock description.
local function descriptionFor(player, humanoid)
	local okUser, userDesc = pcall(function()
		return Players:GetHumanoidDescriptionFromUserIdAsync(player.UserId)
	end)
	if okUser and userDesc then
		return userDesc
	end
	local okDesc, applied = pcall(function()
		return humanoid:GetAppliedDescription()
	end)
	if okDesc and applied then
		return applied
	end
	return Instance.new("HumanoidDescription")
end

local function destroyDescription(desc)
	if desc then
		pcall(function()
			desc:Destroy()
		end)
	end
end

-- Build a stock R6 model from the description. A blank description is the last R6 route, so a
-- loaded non-R6 body is never left as the player body.
local function r6ModelFrom(desc)
	local okModel, model = pcall(function()
		return Players:CreateHumanoidModelFromDescription(desc, Enum.HumanoidRigType.R6)
	end)
	if okModel and model then
		return model
	end
	local okStock, stock = pcall(function()
		local blank = Instance.new("HumanoidDescription")
		local built = Players:CreateHumanoidModelFromDescription(blank, Enum.HumanoidRigType.R6)
		pcall(function()
			blank:Destroy()
		end)
		return built
	end)
	if okStock and stock then
		return stock
	end
	return nil
end

local function swapBody(character, player, desc)
	-- Check again after the description lookup or model creation: the player may have left or
	-- respawned while this spawn was being dressed. Never replace a newer body with a stale one.
	if player.Parent ~= Players or not character.Parent or player.Character ~= character then
		return nil
	end
	local model = r6ModelFrom(desc)
	if not model then
		warn("[BlockyBody] R6 swap failed for " .. tostring(player.Name))
		return nil
	end
	if player.Parent ~= Players or not character.Parent or player.Character ~= character then
		model:Destroy()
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

-- Copy the player's look onto an R6 body, or swap a loaded non-R6 body for stock R6 with that look.
function BlockyBody.swap(character)
	if not character or not character.Parent then
		return nil
	end
	local humanoid = character:FindFirstChildOfClass("Humanoid")
	if not humanoid then
		return nil
	end
	local player = Players:GetPlayerFromCharacter(character)
	if not player then
		return nil
	end
	local desc = descriptionFor(player, humanoid)
	-- descriptionFor yields on the user-id lookup. The old character can be gone, or a new
	-- character may already be current, when it returns; do not apply the look or swap a stale rig.
	if player.Parent ~= Players or not character.Parent or player.Character ~= character
		or not humanoid.Parent then
		destroyDescription(desc)
		return nil
	end
	local result = nil
	if humanoid.RigType == Enum.HumanoidRigType.R6 then
		-- R6 body: copy shirt, pants, skin, torso and accessories from the player's description.
		local ok = pcall(function()
			humanoid:ApplyDescription(desc)
		end)
		if ok then
			result = character
		else
			-- If the description cannot be applied to this body, build a fresh R6 model with the look.
			result = swapBody(character, player, desc)
		end
	else
		result = swapBody(character, player, desc)
	end
	destroyDescription(desc)
	if result then
		result:SetAttribute("HG_BodyRig", "R6")
	end
	return result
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
	StarterPlayer.LoadCharacterAppearance = false
	local template = StarterPlayer:FindFirstChild("StarterCharacter")
	local templateHumanoid = template and template:FindFirstChildOfClass("Humanoid")
	local templateRig = if templateHumanoid then tostring(templateHumanoid.RigType) else "none"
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
	print(string.format("[BlockyBody] R6-only body on: appearance false, StarterCharacter=%s/%s; the watcher copies the player's look and swaps any non-R6 body",
		if template then template.Name else "none", templateRig))
	return true
end

return BlockyBody
