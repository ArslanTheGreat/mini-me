--!nonstrict
-- ServerScriptService/BetaServer/PickaxeOwn
-- Pass 109: one real pickaxe Tool per player, and never a second one.
--
-- The old pickaxe was a welded Model in the hand, so Tool.Activated never fired and the swing was dead.
-- This module puts a real Tool named HG_Pickaxe into the Backpack, and keeps it there: it swaps the tool
-- when BETA_Pick changes, it removes duplicates, and it takes the tool away when no tier is equipped.
-- It only ever touches the player's own Backpack and Character.

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Pickaxe = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Pickaxe"))
local PickaxeOwn = {}

local TOOL_NAME = "HG_Pickaxe"

local function strip(player)
	local bags = { player:FindFirstChildOfClass("Backpack") }
	local char = player.Character
	if char then
		table.insert(bags, char)
	end
	local removed = 0
	for _, holder in ipairs(bags) do
		if holder then
			for _, child in ipairs(holder:GetChildren()) do
				if child.Name == TOOL_NAME then
					child:Destroy()
					removed += 1
				end
			end
		end
	end
	return removed
end

local function currentTier(player)
	local tier = Pickaxe.tierFor(player:GetAttribute("BETA_Pick"))
	if not tier then
		return nil
	end
	-- a tool in hand stays in hand; a tool in the bag stays in the bag
	local held = false
	local char = player.Character
	if char then
		for _, child in ipairs(char:GetChildren()) do
			if child.Name == TOOL_NAME and child:IsA("Tool") then
				held = true
			end
		end
	end
	return tier, held
end

-- exactly one tool, of the right tier, in the right place
function PickaxeOwn.sync(player): string
	local tier, held = currentTier(player)
	if not tier then
		local removed = strip(player)
		return string.format("[PickaxeTool] %s no tier, %d tool(s) removed", player.Name, removed)
	end
	local bag = player:FindFirstChildOfClass("Backpack")
	if not bag then
		return string.format("[PickaxeTool] %s has no Backpack yet", player.Name)
	end
	local keep, wrongTier
	-- look in both places: a tool in the hand must survive, and a tool in the bag is already right
	local holders = { bag, player.Character }
	for _, holder in ipairs(holders) do
		if holder then
	for _, child in ipairs(holder:GetChildren()) do
		if child.Name == TOOL_NAME and child:IsA("Tool") then
			if child:GetAttribute("Tier") == tier then
				keep = child
			else
				wrongTier = child
			end
		end
		end
		end
	end
	if wrongTier then
		wrongTier:Destroy()
		keep = nil
		held = false
	end
	if keep then
		-- the right tool is already there: remove every other one, and keep the one in the hand or the bag
		local removed = 0
		for _, holder in ipairs(holders) do
			if holder then
				for _, child in ipairs(holder:GetChildren()) do
					if child.Name == TOOL_NAME and child ~= keep then
						child:Destroy()
						removed += 1
					end
				end
			end
		end
		return string.format("[PickaxeTool] %s tier %s already %s, %d triangle(s), %d duplicate(s) removed",
			player.Name, tier, if keep.Parent == bag then "in Backpack" else "in hand",
			Pickaxe.triangles(tier), removed)
	end
	local removed = strip(player)
	local tool = Pickaxe.build(tier)
	local handle = tool:FindFirstChild("Handle")
	if not handle then
		tool:Destroy()
		return string.format("[PickaxeTool] %s FAILED: tool built without a Handle", player.Name)
	end
	tool.Parent = bag
	local parts = 0
	for _, child in ipairs(tool:GetChildren()) do
		if child:IsA("BasePart") then
			parts += 1
		end
	end
	return string.format("[PickaxeTool] %s tier %s in Backpack, %d triangles, %d part(s), %d duplicate(s) removed",
		player.Name, tier, Pickaxe.triangles(tier), parts, removed)
end

function PickaxeOwn.start()
	return PickaxeOwn
end

local function watch(player)
	PickaxeOwn.sync(player)
	player:GetAttributeChangedSignal("BETA_Pick"):Connect(function()
		task.wait(0.05)
		PickaxeOwn.sync(player)
	end)
	player.CharacterAdded:Connect(function()
		task.wait(1)
		PickaxeOwn.sync(player)
	end)
end

for _, player in ipairs(Players:GetPlayers()) do
	watch(player)
end
Players.PlayerAdded:Connect(watch)

local report = string.format("[PickaxeTool] ready: one real Tools.Handle tool per player, %s", Pickaxe.describe("timber"))
print(report)
return report
