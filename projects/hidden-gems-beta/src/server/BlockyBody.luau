--!nonstrict
-- ServerScriptService/BetaServer/BlockyBody
-- R6-only player body. Hidden Gems uses a real stock R6 `StarterCharacter` with the flat black
-- jacket and black pants look from Shared/BlockyLook.
--
-- WHAT IT DOES
--   1. Sets `StarterPlayer.LoadCharacterAppearance = false` so the platform does not add a second
--      body or replace the R6 template; the place build ships a real stock R6 StarterCharacter, so
--      the first frame is already R6.
--   2. On every spawn and respawn (`CharacterAdded`), applies a clean stock R6 description to the
--      R6 body with `Humanoid:ApplyDescription`. The description is a fresh `HumanoidDescription`
--      with stock blocky scale (all 1, body type and proportion 0), no accessories, no head mesh
--      override and no player avatar fields. Only the classic Shirt and Pants IDs from
--      `Shared/BlockyLook` are written, and each ID must pass its asset-type check. The player's
--      own avatar description is never read and never applied, so it cannot scale the body or add
--      extra hand or accessory parts. R6 uses HipHeight 0; this module never writes Humanoid.HipHeight.
--   3. Watches for a loaded non-R6 body (for example from an old saved place) and swaps it inside the
--      server `CharacterAdded` callback for stock R6 built from the same clean description:
--      `Players:CreateHumanoidModelFromDescription(desc, Enum.HumanoidRigType.R6)`, keeping the root
--      CFrame, setting `player.Character` and destroying the old body. There is no path that leaves
--      a non-R6 body as the player body, and both routes land on a stock R6 rig at stock sizes.
--
-- The module keeps `BlockyBody.start()` / `dress(character)` API. `start()` is idempotent and is
-- called from both the early `UltimateBoot` script and `GirlCards.start()`.
-- `Config.BLOCKY_BODY.enabled` stays the one switch.

local MarketplaceService = game:GetService("MarketplaceService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local StarterPlayer = game:GetService("StarterPlayer")

local Config = require(ReplicatedStorage:WaitForChild("Shared", 10):WaitForChild("Config", 10))
local BlockyLook = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("BlockyLook"))

local BlockyBody: any = {}
local BODY = Config.BLOCKY_BODY or {}

-- Roblox asset type ids: 11 is a classic Shirt, 12 is classic Pants. Layered clothing uses other
-- types, so this check keeps the look on the 2D classic clothing the R6 body can wear.
local SHIRT_ASSET_TYPE = 11
local PANTS_ASSET_TYPE = 12
local verifiedAssets = {}

-- A catalog id is usable only when Roblox returns the matching classic clothing type. A missing
-- asset, a deleted asset or a network failure returns false, so that slot stays blank and the rig
-- stays stock R6. Successful checks are cached; a failed check is retried on the next spawn.
local function classicAssetOk(assetId, assetType)
	if type(assetId) ~= "number" or assetId <= 0 then
		return false
	end
	if verifiedAssets[assetId] == true then
		return true
	end
	local ok, info = pcall(function()
		return MarketplaceService:GetProductInfo(assetId, Enum.InfoType.Asset)
	end)
	if ok and type(info) == "table" and tonumber(info.AssetTypeId) == assetType then
		verifiedAssets[assetId] = true
		return true
	end
	return false
end

-- A fresh stock R6 description: stock blocky scale values, no accessories and no head mesh
-- override. The tables default to empty, so nothing from a player's avatar can arrive this way.
local function stockDescription()
	local desc = Instance.new("HumanoidDescription")
	desc.HeightScale = 1
	desc.WidthScale = 1
	desc.DepthScale = 1
	desc.HeadScale = 1
	desc.BodyTypeScale = 0
	desc.ProportionScale = 0
	desc.GraphicTShirt = 0
	return desc
end

-- Write only our classic shirt and pants ids onto the clean description. An id that fails its
-- asset check leaves that slot blank; it never falls back to the player's own clothes.
local function withBlockyLook(desc)
	if typeof(desc) ~= "Instance" or not desc:IsA("HumanoidDescription") then
		return desc
	end
	local shirtId = BlockyLook.shirtAssetId
	if classicAssetOk(shirtId, SHIRT_ASSET_TYPE) then
		desc.Shirt = shirtId
	end
	local pantsId = BlockyLook.pantsAssetId
	if classicAssetOk(pantsId, PANTS_ASSET_TYPE) then
		desc.Pants = pantsId
	end
	return desc
end

-- The clean look for this spawn: stock R6 body plus the flat classic clothes. The player's own
-- avatar description is not read, so its scale, head and extra parts cannot reach the rig.
local function descriptionFor(_player, _humanoid)
	return withBlockyLook(stockDescription())
end

local function destroyDescription(desc)
	if desc then
		pcall(function()
			desc:Destroy()
		end)
	end
end

-- Build a stock R6 model from the clean description. A blank stock R6 description is the last
-- route, so a loaded non-R6 body is never left as the player body.
local function r6ModelFrom(desc)
	local okModel, model = pcall(function()
		return Players:CreateHumanoidModelFromDescription(desc, Enum.HumanoidRigType.R6)
	end)
	if okModel and model then
		return model
	end
	local okStock, stock = pcall(function()
		local blank = withBlockyLook(stockDescription())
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
	-- Check again after the model creation: the player may have left or respawned while this
	-- spawn was being swapped. Never replace a newer body with a stale one.
	if player.Parent ~= Players or not character.Parent or player.Character ~= character then
		return nil
	end
	local model = r6ModelFrom(desc)
	if not model then
		-- Pass 52: a failed R6 swap is skipped quietly, never a warning on a normal boot.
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
	print(string.format("[BlockyBody] swapped loaded non-R6 body for stock R6 with the flat BlockyLook clothes: %s",
		tostring(player.Name)))
	return model
end

-- Apply the clean stock R6 look to an R6 body, or swap a loaded non-R6 body for stock R6 with the
-- same clean look.
function BlockyBody.swap(character)
	if typeof(character) ~= "Instance" then
		return nil
	end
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
	-- The character can be gone, or a new character may already be current, when this returns;
	-- do not apply the look or swap a stale rig.
	if player.Parent ~= Players or not character.Parent or player.Character ~= character
		or not humanoid.Parent then
		destroyDescription(desc)
		return nil
	end
	local result = nil
	if humanoid.RigType == Enum.HumanoidRigType.R6 then
		-- R6 body: apply only the clean stock description with the flat classic clothes.
		local ok = pcall(function()
			humanoid:ApplyDescription(desc)
		end)
		if ok then
			result = character
		else
			-- The clean description failed to apply: build a fresh stock R6 model from the same
			-- clean description instead of leaving a partial or non-R6 body.
			result = swapBody(character, player, desc)
		end
	else
		result = swapBody(character, player, desc)
	end
	destroyDescription(desc)
	if result then
		result:SetAttribute("HG_BodyRig", "R6")
		-- ApplyDescription resets the limb colliders. Put the two leg colliders back after the dress so an early
		-- ServerGuard rig repair is not undone and the body can walk on its spawn pad.
		for _, name in ipairs({ "Left Leg", "Right Leg" }) do
			local leg = result:FindFirstChild(name)
			if leg and leg:IsA("BasePart") then
				leg.CanCollide = true
				leg.CanQuery = true
			end
		end
	end
	return result
end

function BlockyBody.dress(character)
	if typeof(character) ~= "Instance" then
		return false
	end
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
	print(string.format("[BlockyBody] R6-only body on: appearance false, StarterCharacter=%s/%s; the watcher applies the stock R6 look and swaps any non-R6 body",
		if template then template.Name else "none", templateRig))
	return true
end

return BlockyBody
