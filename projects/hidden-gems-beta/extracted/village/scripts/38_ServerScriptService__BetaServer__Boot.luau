-- ServerScriptService/BetaServer/Boot  [Script]  enabled=True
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

Players.PlayerAdded:Connect(function(player)
	Save.load(player)
	Save.push(player)
	Inventory.onPlayerAdded(player)
	Save.toast(player, 'Welcome to Sunlit Ledge. Mine the seams.')
end)

for _, player in ipairs(Players:GetPlayers()) do
	Save.load(player)
	Save.push(player)
	Inventory.onPlayerAdded(player)
end
mark('players ready')

Players.PlayerRemoving:Connect(function(player)
	Save.save(player)
end)

task.spawn(function()
	while true do
		task.wait(1)
		MiningService.regrow()
	end
end)

mark('done')
