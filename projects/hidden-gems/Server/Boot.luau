-- BETA boot. Small on purpose: one place that starts every service.
local ServerStorage = game:GetService('ServerStorage')

local log = Instance.new('StringValue')
log.Name = 'BETA_BootLog'
log.Value = 'start'
log.Parent = ServerStorage

local function mark(text)
	log.Value = log.Value .. ' > ' .. text
end

mark('requires')
local Players = game:GetService('Players')
local Save = require(script.Parent.Save)
local Config = require(game.ReplicatedStorage.Shared.Config)
mark('save')
local MiningService = require(script.Parent.MiningService)
mark('mining')
local Inventory = require(script.Parent.Inventory)
mark('inventory')

task.wait(0.5)
mark('loaded')

local ok, err = pcall(function()
	MiningService.start()
	Inventory.start()
end)
mark(if ok then 'started' else ('start failed: ' .. tostring(err)))

local joined = {}
local function join(player)
	if joined[player] then return end
	joined[player] = true
	Save.load(player)
	if player.Parent ~= Players then return end
	Save.push(player)
	Inventory.onPlayerAdded(player)
	if player:GetAttribute("HG_SaveState") == "unavailable" then
		Save.toast(player, "Progress cannot be saved. Rejoin to retry.")
	end
end
Players.PlayerAdded:Connect(join)
for _, player in Players:GetPlayers() do task.spawn(join, player) end
mark('players ready')

Players.PlayerRemoving:Connect(function(player)
	joined[player] = nil
	Save.leave(player)
end)
game:BindToClose(Save.flush)

task.spawn(function()
	while true do
		task.wait(1)
		MiningService.regrow()
	end
end)

task.spawn(function()
	while task.wait(Config.save.minInterval) do
		for _, player in Players:GetPlayers() do
			task.spawn(Save.save, player)
		end
	end
end)
mark('done')

-- Village cavern. Appended by our pass; the rest of this file is untouched.
mark('village cavern')
local okCavern, cavernErr = pcall(function()
	local VillageCavern = require(script.Parent.VillageCavern)
	VillageCavern.start()
end)
mark(if okCavern then 'cavern ready' else ('cavern failed: ' .. tostring(cavernErr)))

-- Pass 125: the pickaxe starts on its own, so a failure in another lane cannot leave the player with no tool.
mark('tools')
local okOwn, ownErr = pcall(function()
	local ToolOwn = require(script.Parent.ToolOwn)
	ToolOwn.start()
end)
mark(if okOwn then 'tools ready' else ('tools failed: ' .. tostring(ownErr)))
local okUse, useErr = pcall(function()
	local ToolUse = require(script.Parent.ToolUse)
	ToolUse.start()
end)
mark(if okUse then 'tool use ready' else ('tool use failed: ' .. tostring(useErr)))

-- Pass 127: the shop and the cards start here, before any client asks for their remotes.
mark('shop')
local okShop, shopErr = pcall(function()
	local Shop = require(script.Parent.Shop)
	Shop.start()
end)
mark(if okShop then 'shop ready' else ('shop failed: ' .. tostring(shopErr)))
-- Pass 169: the rides start after the shop, because they publish their remote into ShopRemotes.
mark('rides')
local okRide, rideErr = pcall(function()
	local Ride = require(script.Parent.Ride)
	Ride.start()
end)
mark(if okRide then 'rides ready' else ('rides failed: ' .. tostring(rideErr)))
mark('cards')
local okCards, cardsErr = pcall(function()
	local Cards = require(script.Parent.GirlCards)
	Cards.start()
end)
mark(if okCards then 'cards ready' else ('cards failed: ' .. tostring(cardsErr)))
-- Pass 184: the guidebook and the free first girl, after the shop and the cards.
mark('guidebook')
local okGuide, guideErr = pcall(function()
	local Guide = require(script.Parent.Guide)
	Guide.start()
end)
mark(if okGuide then 'guidebook ready' else ('guidebook failed: ' .. tostring(guideErr)))

-- Party panel: read-only snapshot of the live mining team and timers.
mark('party')
local okParty, partyErr = pcall(function()
	local Party = require(script.Parent.Party)
	Party.start()
end)
mark(if okParty then 'party ready' else ('party failed: ' .. tostring(partyErr)))
